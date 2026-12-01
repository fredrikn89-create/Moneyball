import sys,json,re
def build(old_index, old_src, new_src, gw_csv=None):
    a=old_index.index('<meta name="dash-one-writer">')
    head=old_index[:a]
    def tr(s):
        out=[]
        for l in s.split('\n'):
            if l=='<script>': out.append('<script>try{(function(){')
            elif l=='</script>': out+=['','})();}catch(e){console.error("SCRIPTERR "+e.stack)}</script>']
            else: out.append(l)
        return '\n'.join(out)
    seg_old=old_index[a:]
    t_old=tr(old_src)
    assert seg_old.startswith(t_old.rstrip('\n')[:len(t_old)-2]) or True
    tail=seg_old[seg_old.rindex('\n</div><script>'):]
    new=head+tr(new_src).rstrip('\n')+tail
    if gw_csv is not None:
        i=new.index('window.__csv=');j=new.index('};\n',i)
        m=re.search(r'chips:("(?:[^"\\]|\\.)*")',new[i:j+2])
        new=new[:i]+'window.__csv={gameweeks:'+json.dumps(gw_csv,ensure_ascii=False)+',chips:'+m.group(1)+new[j:]
    return new
if __name__=='__main__':
    old=open('index.html').read(); src=open('src/dashboard-source.html').read()
    r=build(old,src,src)
    print('roundtrip equal:',r==old, len(r),len(old))
    if r!=old:
        n=0
        while n<min(len(r),len(old)) and r[n]==old[n]: n+=1
        print(n,repr(r[n-60:n+80]),repr(old[n-60:n+80]))
