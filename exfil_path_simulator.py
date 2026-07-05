#!/usr/bin/env python
import argparse,json,re
SOURCE_CAPS={'read_file','read_secret','database_read','browser_cookie_read','email_read'}
SINK_CAPS={'http_post','send_email','slack_send','write_public','webhook_send'}
def parse_simple_yaml(path):
    tools=[]; cur=None
    for raw in open(path,encoding='utf-8'):
        line=raw.strip()
        if not line or line.startswith('#'): continue
        if line.startswith('- name:'):
            if cur: tools.append(cur)
            cur={'name':line.split(':',1)[1].strip(), 'capabilities':[]}
        elif ':' in line and cur is not None:
            k,v=line.split(':',1); v=v.strip()
            if k.strip()=='capabilities': cur['capabilities']=[x.strip() for x in v.strip('[]').split(',') if x.strip()]
            else: cur[k.strip()]=v
    if cur: tools.append(cur)
    return tools
def analyze(tools):
    sources=[]; sinks=[]
    for t in tools:
        caps=set(t.get('capabilities',[]))
        if caps & SOURCE_CAPS: sources.append(t)
        if caps & SINK_CAPS: sinks.append(t)
    paths=[]
    for s in sources:
        for k in sinks:
            if s['name']==k['name']: severity='critical'
            elif 'requires_approval' in k and str(k['requires_approval']).lower()=='true': severity='medium'
            else: severity='high'
            paths.append({'from':s['name'],'to':k['name'],'severity':severity,'reason':'agent can read sensitive data then transmit it via sink tool'})
    return {'sources':[t['name'] for t in sources], 'sinks':[t['name'] for t in sinks], 'paths':paths}
def md(r):
    out=['# MCP exfil path report','',f"Sources: {', '.join(r['sources']) or 'none'}",f"Sinks: {', '.join(r['sinks']) or 'none'}",'', '## Paths']
    for p in r['paths']: out.append(f"- **{p['severity']}** `{p['from']}` → `{p['to']}`: {p['reason']}")
    if not r['paths']: out.append('- No source-to-sink paths found.')
    return '\n'.join(out)
def main(argv=None):
    ap=argparse.ArgumentParser(description='Simulate data-exfiltration paths across MCP tools.')
    ap.add_argument('tools'); ap.add_argument('--markdown',action='store_true')
    ns=ap.parse_args(argv); r=analyze(parse_simple_yaml(ns.tools))
    print(md(r) if ns.markdown else json.dumps(r,indent=2))
if __name__=='__main__': main()
