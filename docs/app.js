const $=s=>document.querySelector(s),box=$('article'),page=$('#page'),title=$('#title')
const apps={projects:'Projects',lab:'Lab',patches:'Patches',terminal:'Terminal',about:'Contact'}
const gh='https://github.com/',me=gh+'ZaneRamseyGP/',x='https://x.com/ZaneRamseyGP'
const link=(href,t)=>'<a href="'+href+'">'+t+' ↗</a>'
const buttons=(items,fn,i)=>'<div class="row">'+items.map(([name],j)=>'<button aria-pressed="'+(i===j)+'" onclick="'+fn+'('+j+')">'+name+'</button>').join('')+'</div>'
$('nav').innerHTML=Object.entries(apps).map(([id,name])=>`<button id="${id}" onclick="go('${id}')"><img alt="" src="${id}.svg">${name}</button>`).join('')
function clock(){$('time').textContent=new Date().toLocaleTimeString('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'})+' ET'}
clock();setInterval(clock,15000)
function pause(still){
 document.body.classList.toggle('still',still)
 $('#pause').textContent=still?'▶':'Ⅱ'
 $('#pause').setAttribute('aria-label',still?'Play animation':'Pause animation')
 if($('#demo'))$('#demo').src=still?'panel-still.png':'panel.webp'
}
pause(matchMedia('(prefers-reduced-motion:reduce)').matches)
$('#pause').onclick=()=>pause(!document.body.classList.contains('still'))
function go(id){location.hash=id}
function openApp(){
 let id=location.hash.slice(1)
 if(!Object.hasOwn(apps,id))id='home'
 box.hidden=id==='home';$('#home').hidden=!box.hidden
 for(const k in apps)$('#'+k).setAttribute('aria-pressed',k===id)
 $('#where').textContent=$('strong').textContent=apps[id]||'Desktop'
 box.style.transform='';box.classList.remove('max');box.scrollTop=0;page.oninput=null;page.replaceChildren()
 if(!box.hidden)({projects,lab,patches,terminal,about})[id]()
}
addEventListener('hashchange',openApp)
addEventListener('keydown',e=>{
 if(e.key==='Escape')go('home')
 if(e.target.tagName==='INPUT'||e.metaKey||e.ctrlKey||e.altKey)return
 if(/^[1-5]$/.test(e.key))go(Object.keys(apps)[Number(e.key)-1])
})
title.onpointerdown=e=>{
 if(e.target.closest('button')||innerWidth<720||box.classList.contains('max'))return
 title.setPointerCapture(e.pointerId)
 const r=box.getBoundingClientRect(),a=e.clientX-r.x,b=e.clientY-r.y
 title.onpointermove=f=>{
 const dx=Math.max(0,Math.min(innerWidth-r.width,f.clientX-a))-(innerWidth-r.width)/2
 const dy=Math.max(44,Math.min(innerHeight-r.height-96,f.clientY-b))-44-($('main').offsetHeight-r.height)/2
 box.style.transform='translate('+dx+'px,'+dy+'px)'
 }
 title.onlostpointercapture=()=>title.onpointermove=null
}
const work=[
 ['Settings','Omarchy Settings','When I change the way my windows tile, I want to see the result before I apply it. I built a native C++ and Qt Quick app to preview layouts, browse themes and search settings in one place.','omarchy-settings','https://zaneramseygp.github.io/omarchy-settings/','Open tutorials'],
 ['Control Center','Control Center','Close the panel while it’s still opening. The animation reverses from the exact point you interrupted it. This is my QML panel for sound, Wi-Fi and brightness.','omarchy-control-center',gh+'user-attachments/assets/c8aa8817-2920-4459-9a6b-e4dd9fd15eab','Full demo'],
 ['Opensky','Opensky for Omarchy','I want speech input on Linux without sending my voice to a server. My fork pairs on-device speech with a companion panel for Wayland.','opensky/tree/opensky-local',me+'opensky/tree/opensky-local','Explore fork']
]
function projects(i=0){
 const [,name,body,repo,url,action]=work[i]
 page.innerHTML=buttons(work,'projects',i)+'<div class="split"><div><h2>'+name+'</h2><p>'+body+'</p><p>'+link(url,action)+'</p>'+(i===2?'':link(me+repo,'Source'))+'</div>'+
 (i<2?'<a href="'+url+'"><img class="shot" alt="'+name+' preview" '+(i?'id="demo" src="'+(document.body.classList.contains('still')?'panel-still.png':'panel.webp')+'"':'src="settings.png"')+'></a>':'<div><small>Signal illustration</small><div id="wave" style="display:flex;align-items:center;height:138px;gap:3px">'+Array.from({length:46},(_,j)=>'<i style="background:#85d8d5;flex:1;height:'+(10+80*Math.abs(Math.sin(j*.38)*Math.cos(j*.12)))+'%;animation:voice '+(.45+j%6*.08)+'s infinite alternate"></i>').join('')+'</div></div>')+'</div>'
 box.scrollTop=0
}
function lab(){
 page.innerHTML=`<small>Research &nbsp; / &nbsp; interactive model</small><h2>What did the fix cost?</h2>
 <p>I’m exploring how developer tools could give a coding agent better feedback on its first failure. How much could we spend on a better first attempt if it saved us three retries?</p>
 <div class="split"><div>
 <label>Cost per attempt <output id="price"></output><input id="cost" type="range" min="1" max="200" value="25"></label>
 <label>Failed attempts <output id="fail"></output><input id="tries" type="range" min="0" max="12" value="3"></label>
 </div><div><small>Cost to pass</small><div id="total"></div><div id="blocks"></div><span id="savings"></span></div></div>
 <p>Illustrative model. Each attempt costs the same and the last one passes. In practice I’d also count the time spent on tests and review.</p>${link(x+'/status/2137884188728525225','My notes on evaluating agents')}`
 function calc(){
 const c=+$('#cost').value,n=+$('#tries').value,m=v=>'$'+(v/100).toFixed(2)
 $('#price').textContent=m(c);$('#fail').textContent=n;$('#total').textContent=m(c*(1+n))
 $('#blocks').innerHTML='<i></i>'.repeat(n+1)
 $('#savings').textContent=n?'A first-pass fix could cost '+m(c*n)+' more per attempt and still break even.':'First attempt passed.'
 }
 page.oninput=calc;calc()
}
const cases=[
 ['Waybar','A quieter desktop','A window on an inactive workspace changed its title 180 times. I proposed skipping Sway tree queries that couldn’t change the active window label.','Background updates',180,0,'Five paired runs under headless Sway. The focused window still produced all 180 updates.','Alexays/Waybar/pull/5568'],
 ['go-yaml','The cost of a copy','A single line of JSON held 40,000 records. While the scanner looked for a possible key, it kept copying its queue. I proposed setting full blocks of 256 tokens aside.','Median peak memory · MiB',722,350,'Five alternating runs. All output hashes matched. The worst case still needs space proportional to the input.','yaml/go-yaml/pull/551'],
 ['MLX','Picking up mid-thought','Generation could stop after reloading a quantized sliding-window prompt cache. I fixed the restore path and compared the next tokens against a live cache.','Matching continuations',128,128,'All 128 reloads in the CPU fixture matched the live continuation. The patch was merged.','joshuaswarren/omarchy-mlx/pull/3116']
]
function patches(i=0){
 const [,name,body,unit,a,b,note,url]=cases[i]
 page.innerHTML=buttons(cases,'patches',i)+'<h2>'+name+'</h2><p>'+body+'</p><small>'+unit+'</small><section>'+[a,b].map((v,j)=>'<p>'+(i===2?['Reloads','Matches']:['Before','Patched'])[j]+' · '+v+'</p><div class="bar"><div style="width:'+100*v/a+'%"></div></div>').join('')+'</section><p>'+note+'</p>'+link(gh+url,'Read the patch')+' <button onclick="patches('+i+')">↻ Replay</button>'
 box.scrollTop=0
}
function terminal(){
 page.innerHTML='<pre>zane@cincinnati ~\n\nType projects, lab, patches, about or home.\nTry whoami, help or clear.\n</pre><form><span>❯</span><input aria-label="Desktop command" spellcheck="false" autocomplete="off" maxlength="64"><button>Enter</button></form>'
 const input=$('form input'),out=$('pre')
 input.focus()
 $('form').onsubmit=e=>{
 e.preventDefault();const cmd=input.value.trim().toLowerCase();input.value=''
 if(cmd==='clear'){out.textContent='';return}
 if(Object.hasOwn(apps,cmd)||cmd==='home'){go(cmd);return}
 out.textContent+='❯ '+cmd+'\n'+(cmd==='whoami'?'Zane Ramsey · Cincinnati · Linux & local AI':cmd==='help'?'projects  lab  patches  about  home  whoami  clear':'Type help for desktop commands.')+'\n'
 box.scrollTop=box.scrollHeight
 }
}
function about(){
 page.innerHTML='<small>Cincinnati, Ohio</small><h2>Zane Ramsey</h2><p>I’m a software and web developer. I build tools for Omarchy, work on local AI and contribute upstream to the projects I use.</p><p>If you maintain a project and have a bug that only shows up after the hundredth try, I’d love to see the issue.</p><div class="row">'+link(x,'Find me on X')+link(me,'GitHub')+link(gh+'search?q=is%3Apr+author%3AZaneRamseyGP+-user%3AZaneRamseyGP&type=pullrequests','Upstream work')+'</div><p>Use 1–5 to switch apps, Esc to return home, or drag a window by its title bar.</p>'
}
openApp()
