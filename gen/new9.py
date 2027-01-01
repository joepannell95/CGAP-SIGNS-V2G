exec(open('/home/claude/packs3/mk.py').read())
G='https://raw.githubusercontent.com/joepannell95/'
P=G+'CGAP-SIGNS-V2G/a27/packs/'
N=[('Y116857','NOTICE','Eyewash Station',['Keep Clear 3 Feet','Keep Access Clear at All Times'],'Shops','Safety Equipment','CGAP-SIGNS-V2F/main/img3/'),
('Y084417','NOTICE','Pharmacy',['Authorized Personnel Only','Escort Required'],'Clinics','Room','CGAP-SIGNS-V2F/main/img3/'),
('Y081978','NOTICE','Pharmacy',['Authorized Personnel Only','Keep Door Closed'],'Clinics','Room','CGAP-SIGNS-V2F/main/img3/'),
('Y115392','NOTICE','Golf Cart Charging',['4 Hour Limit'],'Golf Courses','Ev','CGAP-SIGNS-V2F/main/img3/'),
('Y093130','WARNING','Utility Easement',['Authorized Personnel Only'],'Utilities','Utility','CGAP-SIGNS-V2F/main/img3/'),
('Y148892','CAUTION','Wide Belt Sander',['Tie Back Long Hair','Wear Face Shield'],'Cabinet Shops','Machine','CGAP-SIGNS-V2F/main/img3/'),
('Z000579','CAUTION','Multi Spindle Drill',['Tie Back Long Hair','Watch Your Footing'],'Machine Shops','Machine','CGAP-SIGNS-V2F/main/img4/'),
('Z032116','NOTICE','Basketball Court',['No Loud Music','No Profanity'],'Parks','Property','CGAP-SIGNS-V2F/main/img4/'),
('Z102703','CAUTION','Router Table',['Wear Safety Glasses','Use Proper PPE'],'Woodshops','Machine','CGAP-SIGNS-V2G/main/img4/')]
C=COLS+['Body (HTML)','Vendor','Product Category','Type','Published','Image Src','Image Position','Image Alt Text','Gift Card','SEO Title','SEO Description','Status']
slug=lambda s: re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',s.lower())).strip('-')
low=lambda s: s if s.isupper() else s.lower()
rows=[];hs=[];urls=[]
for k,h,noun,ms,place,theme,img in N:
    sku=f'CGAP-{k}-812'; f=sku.lower(); reads=' / '.join([noun.upper()]+[m.upper() for m in ms]); nl=noun.lower(); pl=place.lower()
    title=f"{h} {noun} Sign, {', '.join(ms)}, for {place}, 8x12 Heavy-Gauge Rust-Resistant Aluminum Sign by CGAP Safety"
    handle=f"{slug(h)}-{slug(noun)}-{'-'.join(slug(m) for m in ms)}-sign-{f}"
    body=(f"<p>{ms[0]}. This {h} sign from CGAP Safety reads: <strong>{reads}</strong>. Made for {pl}.</p><ul>\n"
      f"<li>{ms[0].upper()}: Reads {reads}, so everyone near the {nl} gets the same rule at a glance.</li>\n"
      f"<li>MADE FOR {place.upper()}: Posts at the {nl} where people work, walk or wait, and backs up your own training and rules.</li>\n"
      "<li>HEAVY-GAUGE ALUMINUM: Rigid 8x12 inch aluminum with a rust-resistant, UV-resistant printed finish for indoor and outdoor use.</li>\n"
      "<li>READY TO MOUNT: Four pre-drilled corner holes for screws, rivets, bolts or zip ties on walls, doors, fences, posts and machine guards.</li>\n"
      f"<li>EASY TO READ, MADE IN USA: Bold {h} header and plain block lettering that reads from a distance. Made by CGAP Safety in Amory, Mississippi.</li>\n</ul>")
    wave='Sign Wave '+k[:3] if False else None
    tags=', '.join(['8x12 Aluminum',f'Area: {noun}','CGAP Safety',f'For: {place}','Made in USA','Multi-Pack Available','New Signs',h,f'Theme: {theme}','Best Sellers Jan 2027'])
    rr=prod(handle,title,tags,[(None,sku,227,'29.99')],None)
    seo=f"{h} {noun} {ms[0]} | CGAP Safety"; assert len(seo)<=70,seo
    rr[0].update({'Body (HTML)':body,'Vendor':'CGAP Industries','Product Category':'Business & Industrial > Signage > Safety & Warning Signs','Type':'Safety Sign','Published':'TRUE','Image Src':G+img+f+'.png','Image Position':'1','Image Alt Text':f'{h} {noun} Sign 8x12','Gift Card':'FALSE','SEO Title':seo,'SEO Description':f'{noun} sign reads {reads}. Heavy-Gauge Aluminum, pre-drilled, made in the USA.','Status':'active'})
    rr[1].update({'Image Src':P+f+'-spec.png','Image Position':'2','Image Alt Text':f'{h} {noun} Sign 8x12 aluminum specs'})
    rows+=rr; hs.append(handle); urls+=[rr[0]['Image Src'],rr[1]['Image Src']]
write('/home/claude/packs3/store_new_9.csv',rows,C); json.dump(hs,open('/home/claude/packs3/new9_handles.json','w')); print(len(rows)); print('\n'.join(hs)); open('/home/claude/packs3/urls9.txt','w').write('\n'.join(urls))
