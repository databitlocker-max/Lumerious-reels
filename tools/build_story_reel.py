#!/usr/bin/env python3
"""Build a Lumerious Story Cards reel end to end (locked format, 11 Dec 2026).
usage: python3 tools/build_story_reel.py reels/NNN_slug
needs in the folder: card1.png..card5.png, spec_cards.json, narration.json
writes: NNN_slug_story.mp4 (final, with voice), cover_cards.png; prints thumbnail_offset_ms"""
import sys, os, json, subprocess
REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); folder=os.path.abspath(sys.argv[1])
spec=json.load(open(os.path.join(folder,'spec_cards.json')))
name=f"{spec['id']}_{spec['slug']}"
tmp_v=os.path.join(folder,'_video_music.mp4'); mix=os.path.join(folder,'_voice_mix.wav'); norm=os.path.join(folder,'audio_voice_mix.wav')
music=os.path.join(REPO,'brand','music','lumerious_cards_theme.wav')
r=subprocess.run(['python3',os.path.join(REPO,'tools','build_cards_reel.py'),os.path.join(folder,'spec_cards.json'),tmp_v],check=True,capture_output=True,text=True); print(r.stdout.strip())
subprocess.run(['python3',os.path.join(REPO,'tools','voiceover_mix.py'),'af_bella','1.04',music,mix,os.path.join(folder,'narration.json')],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',mix,'-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','44100',norm],check=True)
out=os.path.join(folder,f'{name}_story.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp_v,'-i',norm,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
for f in (tmp_v,mix): os.remove(f)
print('final',out,round(os.path.getsize(out)/1e6,1),'MB')
