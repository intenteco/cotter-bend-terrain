
"""Make the Cotter drive source geometry from public road data and an elevation raster."""
import json
import math
import random
import struct
import zlib
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import rasterio

ORIGIN = (148.950, -35.326)
METRES = (90905.0, 110950.0)
ELEVATION_DATUM_M = 440.0
SOURCE_URL = 'https://registry.opendata.aws/copernicus-dem/'
ROAD_SOURCE = 'https://services1.arcgis.com/E5n4f1VY84i0xSjy/ArcGIS/rest/services/ACTGOV_ROAD_CENTRELINES/FeatureServer/0'
OSM_SOURCE = 'https://www.openstreetmap.org/copyright'
DEM_NOTICE = ('Produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 '
              'and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS '
              'by the European Union and ESA; all rights reserved.')


def local(lonlat):
    lon, lat = lonlat
    return (round((lon - ORIGIN[0]) * METRES[0], 4),
            round((ORIGIN[1] - lat) * METRES[1], 4))


def geographic(point):
    return (ORIGIN[0] + point[0] / METRES[0], ORIGIN[1] - point[1] / METRES[1])


def length(path):
    return sum(math.dist(a,b) for a,b in zip(path,path[1:]))


def nearest(path, point):
    return min(range(len(path)),key=lambda i:math.dist(path[i],point))


def subdivide(path, step):
    out = [path[0]]
    for a,b in zip(path,path[1:]):
        divisions = max(1,math.ceil(math.dist(a,b)/step))
        out.extend(tuple(x+(y-x)*i/divisions for x,y in zip(a,b))
                   for i in range(1,divisions+1))
    return out


def chain(*paths):
    result = list(paths[0])
    for part in paths[1:]:
        if math.dist(result[-1], part[0]) > 30:
            raise ValueError(f'Road data gap over 30m at {result[-1]} and {part[0]}')
        result.extend(part[1:] if math.dist(result[-1], part[0]) < .01 else part)
    return result


def area_centre(points):
    polygon = points[:-1]
    return tuple(sum(p[i] for p in polygon)/len(polygon) for i in range(2))


def read_course(root):
    raw = json.loads((root/'raw-roads.geojson').read_text(encoding='utf-8'))
    act = {int(f['id']):[local(v) for v in f['geometry']['coordinates']]
           for f in raw['features'] if f['geometry']['type']=='LineString'}
    tree = ET.parse(root/'cotter-osm.xml')
    nodes = {n.get('id'):local((float(n.get('lon')),float(n.get('lat'))))
             for n in tree.findall('node')}
    osm = {int(w.get('id')):[nodes[n.get('ref')] for n in w.findall('nd')
                             if n.get('ref') in nodes] for w in tree.findall('way')}
    primary = chain(act[36420],act[22607][::-1],act[22606][::-1],act[22605][::-1],
                    act[22594][::-1],act[36421],act[36382][::-1],act[36341][::-1])
    primary = subdivide(primary, 4)
    studio_road = local((148.971,-35.325))
    start = nearest(primary, studio_road)
    bend_lane = osm[229273446][::-1]
    bend = area_centre(osm[875544191])
    camp = osm[229273447][-1]
    main = primary[start:nearest(primary,bend_lane[0])+1]
    approach = osm[287683637][::-1]
    camp_branch = approach[:nearest(approach,osm[229273447][0])+1]
    camp_drive = chain(camp_branch,osm[229273447])
    dx,dz = np.asarray(main[2])-main[0]
    norm = math.hypot(dx,dz)
    heading = (dx/norm,dz/norm)
    back = (main[0][0]-heading[0]*18,main[0][1]-heading[1]*18)
    # The authorial Field Studio gateway uses the actual road grade at its junction.
    studio = (back[0]-heading[1]*9,back[1]+heading[0]*9)
    entry = [studio,back,main[0]]
    course = {
       'cotter-bend': chain(entry,main,bend_lane,[bend_lane[-1],bend]),
       'cotter-campground': chain(entry,main[:nearest(main,camp_branch[0])+1],camp_drive),
    }
    parking = {'cotter-field-studio':studio,'cotter-bend':bend,'cotter-campground':camp}
    landmarks = {'shelter':area_centre(osm[1100904094]),'bend_bays':osm[875544191],
                 'rivers':[osm[31150901],osm[1290602905],osm[1290602904]]}
    return parking,course,[entry,main,bend_lane,camp_drive],landmarks


class Heightfield:
    def __init__(self, path, extent, step):
        self.x0,self.z0,x1,z1=extent
        self.step=step
        self.width=math.ceil((x1-self.x0)/step)+1
        self.height=math.ceil((z1-self.z0)/step)+1
        bounds=np.array([(self.x0+x*step,self.z0+z*step)
                          for z in range(self.height) for x in range(self.width)])
        with rasterio.open(path) as dem:
            inverse=~dem.transform
            lon=ORIGIN[0]+bounds[:,0]/METRES[0]
            lat=ORIGIN[1]-bounds[:,1]/METRES[1]
            col,row=inverse*(lon,lat)
            col,row=col-.5,row-.5
            ci,ri=col.astype(int),row.astype(int)
            if not (ci.min()>=0 and ri.min()>=0 and ci.max()+1<dem.width and ri.max()+1<dem.height):
                raise ValueError('Terrain extent exceeds source tile')
            from rasterio.windows import Window
            left,top=ci.min(),ri.min()
            data=dem.read(1,window=Window(left,top,ci.max()-left+2,ri.max()-top+2))
            u,v=col-ci,row-ri
            ci,ri=ci-left,ri-top
            sampled=(1-v)*((1-u)*data[ri,ci]+u*data[ri,ci+1])+v*((1-u)*data[ri+1,ci]+u*data[ri+1,ci+1])
        if sampled.min()<400 or sampled.max()>850:
            raise ValueError('Unexpected or missing Cotter terrain elevations')
        self.rows=(sampled-ELEVATION_DATUM_M).astype('<f4').reshape(self.height,self.width)

    def at(self, point):
        x,z=point
        i=(x-self.x0)/self.step
        j=(z-self.z0)/self.step
        a=min(max(math.floor(i),0),self.width-2)
        b=min(max(math.floor(j),0),self.height-2)
        u,v=min(max(i-a,0),1),min(max(j-b,0),1)
        p,q=self.rows[b,a:a+2]
        r,s=self.rows[b+1,a:a+2]
        return float(p+(q-p)*u+(s-q)*v if u>=v else p+(s-r)*u+(r-p)*v)

    def mesh(self):
        vertices=[]
        colours=[]
        for j,row in enumerate(self.rows):
            for i,y in enumerate(row):
                x,z=self.x0+i*self.step,self.z0+j*self.step
                vertices.append((x,float(y),z))
                variation=(math.sin(x*.011+z*.004)*math.cos(z*.013-x*.003)+1)*.5
                altitude=min(1,max(0,(float(y)-25)/170))
                palette=np.array((.235,.32,.133))* (1-.30*altitude) + np.array((.112,.073,.025))*variation
                colours.append(list(palette))
        triangles=[]
        for j in range(self.height-1):
            for i in range(self.width-1):
                a=j*self.width+i
                c=a+self.width
                triangles.extend([(a,c,c+1),(a,c+1,a+1)])
        return vertices,triangles,colours


def write_glb(path,vertices,triangles,colours):
    binary=bytearray()
    views=[]
    accessors=[]
    def add(array, dtype, component, kind, target, bounds=False):
        data=np.asarray(array,dtype=dtype)
        raw=data.tobytes()
        offset=len(binary)
        binary.extend(raw)
        binary.extend(b'\0'*(-len(binary)%4))
        views.append({'buffer':0,'byteOffset':offset,'byteLength':len(raw),'target':target})
        out={'bufferView':len(views)-1,'componentType':component,'count':len(data),'type':kind}
        if bounds:
            out['min']=data.min(axis=0).tolist()
            out['max']=data.max(axis=0).tolist()
        accessors.append(out)
        return len(accessors)-1
    vertices=np.asarray(vertices,dtype=np.float32)
    tris=np.asarray(triangles,dtype=np.int32)
    n=np.cross(vertices[tris[:,1]]-vertices[tris[:,0]],vertices[tris[:,2]]-vertices[tris[:,0]])
    normals=np.zeros_like(vertices)
    for i in range(3):
        np.add.at(normals,tris[:,i],n)
    magnitude=np.linalg.norm(normals,axis=1)
    normals/=np.maximum(magnitude[:,None],1e-8)
    pos=add(vertices,'<f4',5126,'VEC3',34962,True)
    norm=add(normals,'<f4',5126,'VEC3',34962)
    def png(rgb):
        height,width,_=rgb.shape
        def block(key,data):
            return struct.pack('>I',len(data))+key+data+struct.pack('>I',zlib.crc32(key+data))
        srgb=np.where(rgb<=.0031308,12.92*rgb,1.055*rgb**(1/2.4)-.055)
        raw=(np.clip(srgb,0,1)*255).astype(np.uint8)
        scan=b''.join(b'\0'+row.tobytes() for row in raw)
        return b'\x89PNG\r\n\x1a\n'+block(b'IHDR',struct.pack('>IIBBBBB',width,height,8,2,0,0,0))+block(b'IDAT',zlib.compress(scan,8))+block(b'IEND',b'')
    if path.stem=='cotter-terrain':
        cols=int(np.count_nonzero(vertices[:,2]==vertices[0,2]))
        rows=len(vertices)//cols
        uv=[((i%cols+.5)/cols,(i//cols+.5)/rows) for i in range(len(vertices))]
        image=png(np.asarray(colours).reshape(rows,cols,3))
    else:
        palette=list(dict.fromkeys(map(tuple,colours)))
        uv=[((palette.index(tuple(c))+.5)/len(palette),.5) for c in colours]
        image=png(np.repeat(np.asarray(palette)[None,:,:],2,axis=0))
    uv=add(uv,'<f4',5126,'VEC2',34962)
    image_start=len(binary)
    binary.extend(image)
    binary.extend(b'\0'*(-len(binary)%4))
    image_view=len(views)
    views.append({'buffer':0,'byteOffset':image_start,'byteLength':len(image)})
    idx=add(tris.flatten(),'<u4',5125,'SCALAR',34963)
    result={'asset':{'version':'2.0','generator':'Webizen Cotter landscape authoring'},
            'buffers':[{'byteLength':len(binary)}],'bufferViews':views,'accessors':accessors,
            'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0}],
            'images':[{'bufferView':image_view,'mimeType':'image/png'}],
            'textures':[{'source':0}],
            'materials':[{'pbrMetallicRoughness':{'baseColorTexture':{'index':0},'baseColorFactor':[1,1,1,1],'metallicFactor':0,'roughnessFactor':.92}}],
            'meshes':[{'primitives':[{'attributes':{'POSITION':pos,'NORMAL':norm,'TEXCOORD_0':uv},'indices':idx,'material':0}]}]}
    header=json.dumps(result,separators=(',',':')).encode()
    header+=b' '*(-len(header)%4)
    path.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(header)+len(binary))+
                     struct.pack('<I4s',len(header),b'JSON')+header+
                     struct.pack('<I4s',len(binary),b'BIN\0')+binary)


class Mesh:
    def __init__(self):
        self.vertices=[]
        self.tris=[]
        self.colours=[]
    def strip(self,path,width,height,colour,offset=0):
        if len(path)<2:
            return
        base=len(self.vertices)
        for i,p in enumerate(path):
            a,b=path[max(i-1,0)],path[min(i+1,len(path)-1)]
            dx,dz=b[0]-a[0],b[1]-a[1]
            d=max(math.hypot(dx,dz),.001)
            for side in (-1,1):
                edge=(p[0]-dz/d*(offset+side*width),p[1]+dx/d*(offset+side*width))
                self.vertices.append((edge[0],height(edge),edge[1]))
                self.colours.append(colour)
        for i in range(len(path)-1):
            a=base+2*i
            self.tris.extend([(a,a+1,a+3),(a,a+3,a+2)])
    def polygon(self,points,height,colour):
        # Parking polygons here are convex. Preserve the source boundary.
        vertices=list(points[:-1])
        centre=area_centre(points)
        if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(points,points[1:]))>0:
            vertices.reverse()
        base=len(self.vertices)
        self.vertices.extend((x,height((x,z)),z) for x,z in [centre,*vertices])
        self.colours.extend([colour]*(len(vertices)+1))
        for i in range(len(vertices)):
            self.tris.append((base, base+1+i, base+1+(i+1)%len(vertices)))
    def write(self,path):
        write_glb(path,self.vertices,self.tris,self.colours)


def dump(path, payload):
    path.write_text(json.dumps(payload, ensure_ascii=False, separators=(',',':'))+'\n',encoding='utf-8')


def build(root,out):
    out.mkdir(parents=True,exist_ok=True)
    parking,course,roads,features=read_course(root)
    bounds=(-1650,-1350,2550,1180)
    grid=Heightfield(root/'copernicus.tif',bounds,24)
    write_glb(out/'cotter-terrain.glb',*grid.mesh())
    (out/'cotter-height.f32').write_bytes(grid.rows.tobytes())
    road=Mesh()
    widths=(2.6,3.7,2.35,2.4)
    for number,points in enumerate(roads):
        points=subdivide(points,2.5)
        w=widths[number]
        road.strip(points,w+.42,lambda point:grid.at(point)+.14,(.28,.235,.177))
        road.strip(points,w,lambda point:grid.at(point)+.23,
                   (.10,.103,.092) if number==1 else (.20,.197,.171))
        if number==1:
            for i in range(0,len(points)-3,6):
                road.strip(points[i:i+3],.065,lambda point:grid.at(point)+.30,(.73,.64,.42))
    road.polygon(features['bend_bays'],lambda point:grid.at(point)+.24,(.25,.248,.209))
    road.write(out/'cotter-road.glb')
    water=Mesh()
    for points in features['rivers']:
        water.strip(subdivide(points,4),3.8,lambda point:grid.at(point)+.19,(.075,.26,.25))
    water.write(out/'cotter-river.glb')
    forest=[]
    rng=random.Random(20261123)
    for points in roads[1:]:
        distance=0
        for a,b in zip(points,points[1:]):
            distance+=math.dist(a,b)
            if distance<23:
                continue
            distance=0
            dx,dz=b[0]-a[0],b[1]-a[1]
            d=max(.001,math.hypot(dx,dz))
            for direction in (-1,1):
                side=rng.uniform(11,32)*direction
                pos=(a[0]-dz/d*side,a[1]+dx/d*side)
                if min(math.dist(pos,p) for p in parking.values())>16:
                    forest.append({'x':round(pos[0],2),'y':round(grid.at(pos),2),'z':round(pos[1],2),
                                   'scale':round(rng.uniform(.75,1.55),3),'yaw':round(rng.random()*6.28,3)})
    deck={'format':'webizen.drive-region/v1','terrain':{'origin':[grid.x0,grid.z0],
           'spacing':grid.step,'size':[grid.width,grid.height]},'parking':parking,
           'bounds':bounds,'originWgs84':ORIGIN,'metresPerDegree':METRES,'datumM':ELEVATION_DATUM_M,
           'routes':{key:[[round(x,3),round(z,3)] for x,z in subdivide(points,6)] for key,points in course.items()},
           'roads':[subdivide(p,7) for p in roads], 'roadHalfWidths':widths,
           'lengthsM':{key:round(length(points),1) for key,points in course.items()},
           'forest':forest, 'locations':{key:[v[0],grid.at(v),v[1]] for key,v in parking.items()},
           'shelter':[features['shelter'][0],grid.at(features['shelter']),features['shelter'][1]],
           'coordinates':{key:geographic(v) for key,v in parking.items()},
           'attribution':[DEM_NOTICE,'Road centrelines © Australian Capital Territory, ACTmapi (CC BY 4.0)',
                          'Service roads, parking and river geometry © OpenStreetMap contributors (ODbL)'],
           'sources':[SOURCE_URL,ROAD_SOURCE,OSM_SOURCE]}
    dump(out/'course.json',deck)
    print(json.dumps({'lengthsM':deck['lengthsM'],'locations':deck['locations'],
                      'triangles':2*(grid.width-1)*(grid.height-1),'forest':len(forest)}))

if __name__=='__main__':
    build(Path(sys.argv[1]),Path(sys.argv[2]))
