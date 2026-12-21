#!/usr/bin/env python3
"""Regenerates the mirrored (LTR) stylesheet of index.html from the Hebrew (RTL) one with rtlcss.
Run after any CSS edit:  python3 tools/build_en.py   (needs: npm i rtlcss  in /tmp/rt, or RTLCSS_DIR)"""
import re,subprocess,os,sys,json
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f=os.path.join(root,'index.html'); s=open(f,encoding='utf8').read()
m=re.search(r'<style id="css-he">(.*?)</style>',s,re.S); he=m.group(1)
d=os.environ.get('RTLCSS_DIR','/tmp/rt')
if not os.path.isdir(d+'/node_modules/rtlcss'):
    os.makedirs(d,exist_ok=True); subprocess.run(['npm','init','-y'],cwd=d,capture_output=True); subprocess.run(['npm','i','rtlcss','postcss'],cwd=d,capture_output=True)
open(d+'/in.css','w',encoding='utf8').write(he)
open(d+'/r.js','w').write("const r=require('rtlcss'),fs=require('fs');fs.writeFileSync('out.css',r.process(fs.readFileSync('in.css','utf8'),{autoRename:false}))")
subprocess.run(['node','r.js'],cwd=d,check=True)
en=open(d+'/out.css',encoding='utf8').read()
en+="\n"+open(os.path.join(root,'tools','en-overrides.css'),encoding='utf8').read() if os.path.exists(os.path.join(root,'tools','en-overrides.css')) else ''
block='<!--EN-CSS-START--><style id="css-en" disabled>'+en+'</style><!--EN-CSS-END-->'
s=re.sub(r'<!--EN-CSS-START-->.*?<!--EN-CSS-END-->',lambda _:block,s,flags=re.S)
open(f,'w',encoding='utf8').write(s); print('ok',len(en))
