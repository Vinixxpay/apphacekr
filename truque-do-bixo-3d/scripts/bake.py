import bpy,math,json
from pathlib import Path
from mathutils import Vector
r=Path(__file__).resolve().parents[1];bpy.ops.wm.open_mainfile(filepath=str(r/'mascotes-editaveis.blend'));s=bpy.context.scene;jaw=json.loads((r/'data/jaw.json').read_text());words=json.loads((r/'data/words.json').read_text())
def clamp(v):return max(0,min(1,v))
def ease(v):v=clamp(v);return v*v*(3-2*v)
def key(o,field,f):o.keyframe_insert(data_path=field,frame=f)
def bone(o,a,b,f):
 a=Vector(a);b=Vector(b);d=b-a;o.location=(a+b)/2;o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((0,1,0)).rotation_difference(d.normalized());o.scale=(1,d.length,1)
 for p in ['location','rotation_quaternion','scale']:key(o,p,f)
for i in range(0,1800,2):
 f=i+1;t=i/30;demo=15<=t<48;outro=t>=48;rev=ease((t-7)/.7)
 for actor,sign in [('tiger',-1),('lion',1)]:
  root=bpy.data.objects[actor];root.scale=(.60,)*3 if demo else ((.86,)*3 if outro else (.92,)*3);root.location=(sign*(1.17 if demo else 1 if outro else .93),-1.90 if demo else 0,0)
  if t<7 and actor=='tiger':root.scale=(1,)*3;root.location.x=-.98;root.location.z=.03*min(t,4)
  for p in ['location','scale']:key(root,p,f)
  for ob in root.children_recursive:
   if not ob.name.startswith(actor+'_phone'):
    ob.hide_render=t<7 and actor=='lion';key(ob,'hide_render',f)
  h=bpy.data.objects[actor+'_head'];energy=jaw[actor][i];h.rotation_euler=(.015*math.sin(t*2+.8),.025*math.sin(t*1.4+sign),.014*math.sin(t*1.7+sign))
  if t<3 and actor=='tiger':h.rotation_euler.y=.16*math.sin(t*3.3)
  elif t<7 and actor=='tiger':h.rotation_euler.y=.015
  key(h,'rotation_euler',f);w=next((w for w in words if w['actor']==actor and w['start']<=t<w['end']),None);width=1;op=energy
  if w:
   txt=''.join(c for c in w['text'].lower() if c.isalpha());p=clamp((t-w['start'])/max(.04,w['end']-w['start']));ch=txt[min(len(txt)-1,int(p*len(txt)))] if txt else 'a';op*=.17 if ch in 'mbp' else .78 if ch in 'ou' else 1;width=.76 if ch in 'ou' else 1.08 if ch in 'ei' else 1
  j=bpy.data.objects[actor+'_jaw'];j.location.y=-.12*op;j.rotation_euler.x=.09*op;key(j,'location',f);key(j,'rotation_euler',f);c=bpy.data.objects[actor+'_cavity'];c.scale.x=.245*width;c.scale.y=.065*(.16+2.75*op);key(c,'scale',f)
  tongue=bpy.data.objects[actor+'_tongue'];tongue.hide_render=op<=.32 or (t<7 and actor=='lion');key(tongue,'hide_render',f)
  for side,d in [('L',-1),('R',1)]:
   e=bpy.data.objects[actor+'_eye_'+side];blink=1-.96*math.exp(-(((t+sign*.71)%3.7-1.9)/.075)**2);e.scale=(.9,.86*blink,1);key(e,'scale',f)
   shoulder=(d*.49,1.42,0);wrist=Vector((d*.66,.83+.035*math.sin(t*2+d),.24));elbow=Vector((d*.74,1.03,.12))
   if not demo and actor=='lion' and side=='L':wrist=Vector((-.38,1.03,.64));elbow=Vector((-.79,1.07,.14))
   if t<7 and actor=='tiger' and side=='L':
    k=ease((t-2.2)/.6)*(1-ease((t-5.3)/.5));wrist=wrist.lerp(Vector((-.42,1.98,.56)),k);elbow=elbow.lerp(Vector((-.78,1.45,.22)),k)
   if 7.7<=t<12 and actor=='tiger' and side=='R':
    k=.8*ease((t-7.7)/.6);wrist=wrist.lerp(Vector((.90,1.25,.60)),k);elbow=elbow.lerp(Vector((.72,1.26,.2)),k)
   if outro:
    if (actor=='tiger' and side=='R') or (actor=='lion' and side=='L'):wrist=Vector((d*.63,1.06,.5))
    else:wrist.y+=energy*.18
   bone(bpy.data.objects[actor+'_upper_'+side],shoulder,elbow,f);bone(bpy.data.objects[actor+'_fore_'+side],elbow,wrist,f);hand=bpy.data.objects[actor+'_hand_'+side];hand.location=wrist;hand.rotation_euler=(-.06,0,d*-.24+.07*math.sin(t*2)*energy)
   if 7.7<=t<12 and actor=='tiger' and side=='R':hand.rotation_euler.z=-1.75
   key(hand,'location',f);key(hand,'rotation_euler',f)
  phone=bpy.data.objects[actor+'_phone']
  for ob in [phone,*phone.children_recursive]:ob.hide_render=actor=='tiger' or demo or outro;key(ob,'hide_render',f)
 cam=s.camera
 if t<7.8:
  k=ease((t-7)/.8);cam.location=(-.98*(1-k)-.15*k,2.08*(1-k)+1.68*k,4.4*(1-k)+8.4*k);target=Vector((-.98*(1-k),2.06*(1-k)+1.5*k,.05))
 elif t<12:cam.location=(0,1.72,8.4);target=Vector((0,1.48,0))
 elif t<15:cam.location=(.50,1.86,7);target=Vector((.42,1.62,0))
 elif demo:cam.location=(0,1,8);target=Vector((0,1,0))
 else:cam.location=(0,1.48,8.6);target=Vector((0,1.44,0))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=49.46
 for p in ['location','rotation_euler']:key(cam,p,f)
 for name,energy in [('WarmKey',7+693*rev),('GreenRim',40+460*rev),('Fill',2+248*rev)]:bpy.data.objects[name].data.energy=energy;key(bpy.data.objects[name].data,'energy',f)
 if i%300==0:print('BAKE',i,flush=True)
s.render.use_sequencer=False;s.camera.data.sensor_fit='VERTICAL';s.camera.data.sensor_height=36;s.frame_set(1);editor=s.sequence_editor_create();strips=editor.strips if hasattr(editor,'strips') else editor.sequences
try:strips.new_sound('Narração e trilha',str(r/'public/audio/mix.wav'),channel=1,frame_start=1)
except Exception as e:print('AUDIO_STRIP',e)
bpy.ops.file.make_paths_relative();bpy.ops.wm.save_as_mainfile(filepath=str(r/'mascotes-editaveis.blend'));print('ANIMATION_BAKED')
