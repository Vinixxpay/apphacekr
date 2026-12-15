import bpy,math,random
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1];random.seed(12)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
M={}
def material(name,color,metal=0):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=.46;p.inputs['Metallic'].default_value=metal;M[name]=m;return m
for n,c in {'orange':(.92,.32,.045),'cream':(.94,.80,.53),'black':(.017,.013,.011),'white':(.94,.93,.85),'iris':(.32,.15,.025),'pink':(.58,.13,.15),'tigerJacket':(.035,.095,.075),'lionJacket':(.13,.16,.11),'pants':(.028,.035,.038),'gold':(.76,.43,.10),'maneDark':(.30,.125,.025),'maneGold':(.61,.29,.055),'lionFur':(.71,.43,.14),'phone':(.022,.027,.033),'screen':(.04,.25,.13),'nose':(.13,.065,.038)}.items():material(n,c,.12 if n=='phone' else 0)
def group(name,parent=None,loc=(0,0,0)):
 o=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(o);o.parent=parent;o.location=loc;return o
sphere=None
def ell(name,loc,scale,mat,parent=None):
 global sphere
 if sphere is None:
  bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);o=bpy.context.object;sphere=o.data.copy();bpy.data.objects.remove(o,do_unlink=True)
 o=bpy.data.objects.new(name,sphere.copy());bpy.context.collection.objects.link(o);o.parent=parent;o.location=loc;o.scale=scale;o.data.materials.append(M[mat]);o.color=M[mat].diffuse_color
 for p in o.data.polygons:p.use_smooth=True
 return o
def tube(name,points,radius,mat,parent=None):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.resolution_u=6;c.bevel_depth=radius;c.bevel_resolution=3;s=c.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
 for b,p in zip(s.bezier_points,points):b.co=p;b.handle_left_type='AUTO';b.handle_right_type='AUTO'
 o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.parent=parent;c.materials.append(M[mat]);return o
def stripe(name,points,width,parent):
 pts=[]
 for a,b in zip(points[:-1],points[1:]):
  for k in range(9):
   u=k/9;pts.append((a[0]*(1-u)+b[0]*u,a[1]*(1-u)+b[1]*u))
 pts.append((points[-1][0],points[-1][1]));verts=[]
 for i,(x,y) in enumerate(pts):
  a=pts[max(0,i-1)];b=pts[min(len(pts)-1,i+1)];dx=b[0]-a[0];dy=b[1]-a[1];ln=max(.001,math.hypot(dx,dy));w=width*(.15+.85*math.sin(math.pi*i/(len(pts)-1))**.55)
  for side in [-1,1]:
   xx=x+side*(-dy/ln)*w/2;yy=y+side*(dx/ln)*w/2;zz=.48*math.sqrt(max(.006,1-(xx/.61)**2-(yy/.63)**2))+.009;verts.append((xx,yy,zz))
 faces=[]
 for i in range(len(pts)-1):faces.extend([(2*i,2*i+3,2*i+1),(2*i,2*i+2,2*i+3)])
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update();ob=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(ob);ob.parent=parent;mesh.materials.append(M['black'])
 for poly in mesh.polygons:poly.use_smooth=True
 return ob
def box(name,loc,scale,mat,parent=None,bevel=.06):
 bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.name=name;o.parent=parent;o.location=loc;o.scale=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('Soft edges','BEVEL');b.width=bevel;b.segments=3;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');o.data.materials.append(M[mat]);return o
def bone(name,parent,radius):
 bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=radius,depth=1);o=bpy.context.object;o.name=name;o.parent=parent;o.rotation_euler.x=math.pi/2;bpy.ops.object.transform_apply(location=False,rotation=True,scale=False);o.data.materials.append(M['orange' if parent.name=='tiger' else 'lionFur'])
 for p in o.data.polygons:p.use_smooth=True
 return o
for actor in ['tiger','lion']:
 a=group(actor,loc=(-1 if actor=='tiger' else 1,0,0));a['role']='Original adult cartoon mascot';fur='orange' if actor=='tiger' else 'lionFur';jacket='tigerJacket' if actor=='tiger' else 'lionJacket'
 ell(actor+'_body',(0,.94,0),(.57,.68,.34),jacket,a);ell(actor+'_shirt',(0,1.12,.285),(.33,.47,.075),'cream',a);ell(actor+'_neck',(0,1.62,0),(.30,.25,.28),fur,a)
 for side in [-1,1]:
  x=side*.22;ell(actor+f'_leg{side}',(x,.22,0),(.23,.40,.23),'pants',a);ell(actor+f'_boot{side}',(x,-.08,.14),(.25,.15,.36),'black',a)
  ob=box(actor+f'_collar{side}',(side*.22,1.54,.31),(.14,.38,.07),jacket,a,.04);ob.rotation_euler.z=side*.35
 for j in range(3):ell(actor+f'_button{j}',(0,1.21-j*.19,.382),(.023,.023,.018),'gold',a)
 head=group(actor+'_head',a,(0,2.08,0))
 if actor=='lion':
  for ring in range(2):
   for j in range(18):
    th=j*2*math.pi/18+ring*.14;x=math.sin(th)*(.61+ring*.04);y=math.cos(th)*(.67+ring*.05)
    ob=ell(actor+f'_mane_{ring}_{j}',(x,y,-.16-ring*.09),(.21+.01*ring,.34,.18),'maneGold' if (j+ring)%3 else 'maneDark',head);ob.rotation_euler.z=-th
 ell(actor+'_skull',(0,0,0),(.61,.63,.48),fur,head)
 for side in [-1,1]:
  ell(actor+f'_ear{side}',(side*.53,.43,-.02),(.19,.205,.11),'black' if actor=='tiger' else 'maneDark',head);ell(actor+f'_earInner{side}',(side*.53,.44,.075),(.125,.14,.04),'cream',head)
  eye=group(actor+f'_eye_{"L" if side<0 else "R"}',head,(side*.255,.155,.445));ell(actor+f'_socket{side}',(0,0,-.025),(.172,.172,.09),'black',eye);ell(actor+f'_eyeWhite{side}',(0,0,.02),(.148,.15,.075),'white',eye)
  pupil=group(actor+f'_pupil_{"L" if side<0 else "R"}',eye,(0,0,.08));ell(actor+f'_iris{side}',(0,0,0),(.070,.084,.025),'iris',pupil);ell(actor+f'_pupilCore{side}',(0,0,.022),(.036,.057,.014),'black',pupil);ell(actor+f'_glint{side}',(-.017,.031,.036),(.017,.022,.008),'white',pupil)
  brow=ell(actor+f'_brow_{"L" if side<0 else "R"}',(side*.255,.365,.465),(.175,.050,.055),'black' if actor=='tiger' else 'maneDark',head);brow.rotation_euler.z=side*-.15
  ell(actor+f'_upperLid{side}',(side*.255,.275,.489),(.17,.065,.087),fur,head)
  ell(actor+f'_lowerLid{side}',(side*.255,.015,.47),(.16,.034,.073),fur,head)
  ell(actor+f'_muzzle{side}',(side*.15,-.18,.445),(.235,.18,.19),'cream',head)
  for k in range(3):ell(actor+f'_freckle{side}_{k}',(side*(.18+.04*(k%2)),-.16-.052*k,.622),(.012,.012,.008),'black',head)
  for k in range(2):tube(actor+f'_whisker{side}_{k}',[(side*.28,-.23-.06*k,.59),(side*.48,-.20-.08*k,.60),(side*.69,-.16-.11*k,.55)],.006,'cream',head)
 ell(actor+'_nose',(0,-.115,.635),(.125,.082,.085),'black' if actor=='tiger' else 'nose',head)
 mouth=group(actor+'_mouth',head,(0,-.345,.47));ell(actor+'_cavity',(0,-.015,.065),(.245,.065,.075),'black',mouth)
 jaw=group(actor+'_jaw',mouth);ell(actor+'_chin',(0,-.075,.035),(.29,.11,.15),'cream',jaw);ell(actor+'_tongue',(0,.025,.12),(.095,.025,.014),'pink',jaw);box(actor+'_teeth',(0,.035,.155),(.23,.037,.025),'white',mouth,.009)
 if actor=='tiger':
  for side in [-1,1]:
   stripe(f'stripe_forehead{side}',[(side*.35,.50),(side*.29,.40),(side*.19,.33)],.075,head)
   for k in range(3):stripe(f'stripe_cheek{side}_{k}',[(side*.565,.12-k*.13),(side*.50,.06-k*.13),(side*.40,.01-k*.13)],.074-k*.006,head)
  stripe('stripe_center',[(0,.58),(0,.46),(0,.29)],.078,head)
 for side,label in [(-1,'L'),(1,'R')]:
  bone(actor+'_upper_'+label,a,.137);bone(actor+'_fore_'+label,a,.12);hand=group(actor+'_hand_'+label,a)
  ell(actor+'_palm_'+label,(0,0,0),(.165,.19,.12),fur,hand)
  for j in range(3):ell(actor+f'_finger_{label}_{j}',((j-1)*.085,.15+(0.04 if j==0 else 0),.015),(.052,.115,.066),fur,hand)
  ell(actor+'_thumb_'+label,(-.16,.025,.04),(.075,.11,.075),fur,hand)
 tailpoints=[(.45,.45,-.29),(.83,.40,-.38),(1.00,.63,-.37),(.94,.98,-.32)];tube(actor+'_tail',tailpoints,.065,fur,a)
 if actor=='lion':ell('lion_tail_tuft',(.94,.98,-.32),(.13,.17,.12),'maneDark',a)
 phone=group(actor+'_phone',a,(-.33,1.02,.65));box(actor+'_phoneCase',(0,0,0),(.39,.72,.075),'phone',phone,.05);box(actor+'_phoneScreen',(0,0,.043),(.345,.64,.016),'screen',phone,.035);ell(actor+'_phoneCamera',(0,.29,.06),(.018,.018,.006),'black',phone)
 if actor=='tiger':phone.hide_render=True;phone.hide_viewport=True
# Save a fully editable scene with named head, jaw, eye and arm controls.
s=bpy.context.scene;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100;s.render.fps=30;s.frame_start=1;s.frame_end=1800
bpy.ops.object.camera_add(location=(0,1.7,8.8));cam=bpy.context.object;cam.name='PreviewCamera';cam.rotation_euler=(Vector((0,1.5,0))-cam.location).to_track_quat('-Z','Y').to_euler();s.camera=cam
s.world.color=(.035,.025,.015)
for name,loc,col,power in [('WarmKey',(-3,5,4),(1,.65,.33),700),('GreenRim',(3,3,-2),(.4,1,.3),500),('Fill',(3,2,4),(.5,.65,1),250)]:
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.color=col;o.data.shape='DISK';o.data.size=4;o.rotation_euler=(Vector((0,1.5,0))-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.wm.save_as_mainfile(filepath=str(R/'mascotes-editaveis.blend'))
# glTF uses these explicit Y-up coordinates. Cameras/lights are provided by the React renderer.
bpy.ops.export_scene.gltf(filepath=str(R/'public/mascotes.glb'),export_format='GLB',export_yup=False,export_cameras=False,export_lights=False,export_extras=True)
print('MASCOTS_READY',len(bpy.data.objects))
