(function(){
  var d=document,C=window.SAAR_CONFIG||{};
  d.documentElement.classList.remove('no-js');
  /* clickjacking: GitHub Pages cannot send X-Frame-Options, so break out of frames in-page */
  if(window.top!==window.self){
    try{window.top.location.replace(window.self.location.href)}
    catch(e){d.documentElement.style.display='none'}
  }
  /* hero video: poster only on phones and when the visitor prefers reduced motion */
  (function(){
    var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var phone=window.matchMedia('(max-width: 768px)').matches;
    d.querySelectorAll('.hero-video').forEach(function(vid){
      if(reduce||phone){vid.remove();return}
      [['webm','video/webm'],['mp4','video/mp4']].forEach(function(t){
        var src=vid.getAttribute('data-'+t[0]);
        if(!src)return;
        var s=d.createElement('source');s.src=src;s.type=t[1];vid.appendChild(s);
      });
      vid.muted=true;vid.playsInline=true;vid.loop=true;
      vid.load();
      var p=vid.play();if(p&&p.catch)p.catch(function(){});
    });
  })();
  /* nav */
  var nav=d.querySelector('.nav'),btn=d.querySelector('.menu-btn'),menu=d.getElementById('menu');
  if(btn){btn.addEventListener('click',function(){var o=menu.classList.toggle('open');btn.setAttribute('aria-expanded',o)});}
  var onS=function(){nav&&nav.classList.toggle('scrolled',scrollY>8)};addEventListener('scroll',onS,{passive:true});onS();
  /* login dropdown */
  var login=d.querySelector('.login'), lbtn=d.getElementById('login-btn'), lpanel=d.getElementById('login-menu');
  if(login&&lbtn&&lpanel){
    var hoverT=null, mq=window.matchMedia('(max-width:1240px)');
    function isMobile(){return mq.matches}
    function openLogin(){if(isMobile())return;clearTimeout(hoverT);login.classList.add('open');lbtn.setAttribute('aria-expanded','true')}
    function closeLogin(){clearTimeout(hoverT);login.classList.remove('open');lbtn.setAttribute('aria-expanded','false')}
    function items(){return [].slice.call(lpanel.querySelectorAll('.login-item'))}
    lbtn.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();if(isMobile())return;if(login.classList.contains('open')){if(login.matches(':hover'))return;closeLogin()}else openLogin()});
    login.addEventListener('mouseenter',function(){if(!isMobile())openLogin()});
    login.addEventListener('mouseleave',function(){if(!isMobile())hoverT=setTimeout(closeLogin,180)});
    d.addEventListener('click',function(e){if(!login.contains(e.target))closeLogin()});
    d.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&login.classList.contains('open')){e.preventDefault();closeLogin();lbtn.focus()}
    });
    lbtn.addEventListener('keydown',function(e){
      if(isMobile())return;
      if(e.key==='ArrowDown'||e.key==='Enter'||e.key===' '){e.preventDefault();openLogin();var a=items()[0];a&&a.focus()}
    });
    lpanel.addEventListener('keydown',function(e){
      if(isMobile())return;
      var its=items(),i=its.indexOf(d.activeElement);
      if(e.key==='ArrowDown'){e.preventDefault();its[(i+1+its.length)%its.length].focus()}
      else if(e.key==='ArrowUp'){e.preventDefault();its[(i-1+its.length)%its.length].focus()}
      else if(e.key==='Home'){e.preventDefault();its[0].focus()}
      else if(e.key==='End'){e.preventDefault();its[its.length-1].focus()}
    });
    mq.addEventListener('change',closeLogin);
  }

  /* reveal */
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');if(e.target.dataset.count!=null)count(e.target);io.unobserve(e.target)}})},{threshold:.15}):null;
  d.querySelectorAll('.reveal,.flow,.tl,[data-count]').forEach(function(el){io?io.observe(el):el.classList.add('in')});
  function count(el){
    var to=parseFloat(el.dataset.count),suf=el.dataset.suffix||'',pre=el.dataset.prefix||'',t0=null,dur=1300;
    if(isNaN(to)){el.textContent=el.dataset.count;return}
    if(matchMedia('(prefers-reduced-motion: reduce)').matches){el.textContent=pre+to+suf;return}
    function f(t){t0=t0||t;var p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);el.textContent=pre+Math.round(to*e)+suf;if(p<1)requestAnimationFrame(f)}
    requestAnimationFrame(f);
  }
  if(!io)d.querySelectorAll('[data-count]').forEach(count);
  /* achievement board */
  var board=d.getElementById('board');
  if(board&&C.board){
    var B=C.board,keys=['evaluated','companies','projects','team','partners'];
    function setYear(y){
      var v=B[y],tgt=y!=='2026';
      board.querySelectorAll('.tab').forEach(function(t){t.setAttribute('aria-selected',t.dataset.year===y)});
      board.querySelector('.board-note').textContent=v.note;
      board.querySelectorAll('[data-m]').forEach(function(el){
        var m=el.dataset.m,val=v[m];
        if(m==='valuation'){el.removeAttribute('data-count');el.textContent=val||'To be set';return}
        el.dataset.suffix=(tgt||m==='partners'||m==='reach')?'+':'';
        el.dataset.count=val;count(el);
      });
      board.querySelectorAll('[data-n]').forEach(function(el){var t=v[el.dataset.n];if(t)el.textContent=t});
      var vl=board.querySelector('[data-vlabel]');if(vl)vl.textContent=tgt?'Group valuation (target not published)':'Total group valuation';
      var max={evaluated:100,companies:4,team:30,partners:50};
      board.querySelectorAll('.bar-row').forEach(function(r){var m=r.dataset.bar;
        r.querySelector('.bar-a').style.width=(B['2026'][m]/Math.max(B['2027'][m],B['2026'][m])*100)+'%';
        r.querySelector('.bar-b').style.width='100%';
        r.querySelector('b').textContent=B['2026'][m]+' → '+B['2027'][m]+'+';});
    }
    board.querySelectorAll('.tab').forEach(function(t){t.addEventListener('click',function(){setYear(t.dataset.year)})});
    var started=false,ob=io?new IntersectionObserver(function(es){if(es[0].isIntersecting&&!started){started=true;setYear('2026')}},{threshold:.2}):null;
    ob?ob.observe(board):setYear('2026');
    var metrics=[].slice.call(board.querySelectorAll('.metric'));
    var bars=[].slice.call(board.querySelectorAll('.bar-row'));
    var reach=board.querySelector('.reach');
    var pinned=null;
    var canHover=window.matchMedia('(hover:hover) and (pointer:fine)');
    board.querySelectorAll('[data-path]').forEach(function(el){
      var k=el.dataset.path,a=B['2026'][k],b=B['2027'][k];
      if(typeof a==='number'&&typeof b==='number'){el.hidden=false;el.textContent='Growth path: '+a+' in 2026, toward '+b+'+ in 2027.';}
    });
    function syncPin(){
      metrics.forEach(function(m){
        var on=m.dataset.metric===pinned;
        m.classList.toggle('is-on',on);
        var btn=m.querySelector('.metric-toggle');
        if(btn)btn.setAttribute('aria-expanded',on?'true':'false');
        var det=m.querySelector('.metric-detail');
        if(det)det.inert=!on;
      });
      bars.forEach(function(b){b.setAttribute('aria-pressed',pinned&&b.dataset.bar===pinned?'true':'false')});
    }
    function light(key){
      board.classList.toggle('is-linked',!!key);
      metrics.forEach(function(m){m.classList.toggle('is-lit',!!key&&m.dataset.metric===key)});
      bars.forEach(function(b){b.classList.toggle('is-lit',!!key&&b.dataset.bar===key)});
      if(reach)reach.classList.toggle('is-lit',key==='reach');
    }
    function pin(key){
      pinned=pinned===key?null:key;
      syncPin();
      light(pinned);
    }
    function inView(el){var r=el.getBoundingClientRect();return r.top>=72&&r.bottom<=innerHeight-8}
    metrics.forEach(function(m){
      var key=m.dataset.metric,btn=m.querySelector('.metric-toggle'),det=m.querySelector('.metric-detail');
      if(det)det.inert=true;
      if(!btn)return;
      btn.addEventListener('click',function(){pin(key)});
      m.addEventListener('mouseenter',function(){if(canHover.matches)light(key)});
      m.addEventListener('mouseleave',function(){if(canHover.matches)light(pinned)});
    });
    bars.forEach(function(b){
      var key=b.dataset.bar;
      b.addEventListener('click',function(){
        pin(key);
        var card=d.getElementById('metric-'+key);
        if(card&&pinned===key&&!inView(card))card.scrollIntoView({behavior:'smooth',block:'nearest'});
      });
      b.addEventListener('mouseenter',function(){if(canHover.matches)light(key)});
      b.addEventListener('mouseleave',function(){if(canHover.matches)light(pinned)});
    });
    if(reach){
      reach.addEventListener('mouseenter',function(){if(canHover.matches)light('reach')});
      reach.addEventListener('mouseleave',function(){if(canHover.matches)light(pinned)});
    }
    d.addEventListener('keydown',function(e){
      if(e.key!=='Escape'||!pinned)return;
      var btn=board.querySelector('[data-metric="'+pinned+'"] .metric-toggle');
      pinned=null;syncPin();light(null);
      if(btn)btn.focus();
    });
  }
  /* partner network: "how we pay" popups */
  (function(){
    var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,root=d.documentElement;
    d.querySelectorAll('[data-way]').forEach(function(card){
      var dlg=d.getElementById('way-'+card.dataset.way);
      if(!dlg||typeof dlg.showModal!=='function')return;
      var closing=false;
      function open(){
        if(dlg.open)return;
        closing=false;dlg.showModal();root.classList.add('wd-lock');
        dlg.querySelector('.wd-card').scrollTop=0;
        requestAnimationFrame(function(){requestAnimationFrame(function(){dlg.classList.add('show')})});
      }
      function close(){
        if(!dlg.open||closing)return;
        closing=true;dlg.classList.remove('show');
        setTimeout(function(){if(dlg.open)dlg.close()},reduce?0:240);
      }
      card.addEventListener('click',open);
      dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.closest('[data-close]'))close()});
      dlg.addEventListener('cancel',function(e){e.preventDefault();close()});
      dlg.addEventListener('close',function(){closing=false;dlg.classList.remove('show');root.classList.remove('wd-lock');try{card.focus({preventScroll:true})}catch(_){}});
    });
  })();
  /* pathway chooser */
  d.querySelectorAll('.choice').forEach(function(c){c.addEventListener('click',function(){
    d.querySelectorAll('.choice').forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    var a=d.getElementById('answer');a.hidden=false;a.querySelector('p').innerHTML=c.dataset.answer;var l=a.querySelector('a');l.href=c.dataset.href;
  })});
  /* Asif photo */
  if(C.asifPhoto){var ap=d.getElementById('asif-pic');if(ap){ap.innerHTML='<img src="'+C.asifPhoto+'" alt="Asif Raza, Director and Co-founder of SAAR Holdings Ltd" loading="lazy">'}}
  /* enquiry form */
  var form=d.getElementById('enquiry');
  if(form){
    var step=1,steps=form.querySelectorAll('[data-step]'),prog=d.querySelectorAll('.progress li');
    var q=new URLSearchParams(location.search);
    var purposeQ=(q.get('purpose')||'').trim();
    var sourceQ=(q.get('source')||'').trim().toLowerCase();
    var partnerArrival=sourceQ==='partner'||/^partnership$/i.test(purposeQ);
    var picked=q.get('organisation')||q.get('company');
    if(partnerArrival){
      var hold=form.querySelector('input[name=organisation][value="SAAR Holdings Ltd"]');
      if(hold)hold.checked=true;
    }else if(picked){var c=form.querySelector('input[name=organisation][value="'+picked+'"]');if(c)c.checked=true}
    var purposeEl=form.querySelector('#purpose');
    if(partnerArrival&&purposeEl)purposeEl.value='Partnership';
    else if(purposeQ&&purposeEl){
      var match=[].slice.call(purposeEl.options).filter(function(o){return o.value.toLowerCase()===purposeQ.toLowerCase()||o.text.toLowerCase()===purposeQ.toLowerCase()})[0];
      purposeEl.value=match?match.value:purposeQ;
    }
    var msg=form.querySelector('#message'), hint=d.getElementById('msg-hint');
    var defaultPh='Tell us briefly about your business, deal or idea.';
    function promptFor(p){
      if(/partnership/i.test(p))return 'Helpful to include: trade/profession, area covered, capacity, accreditations.';
      if(/sell my business|strategic acquisition|operational management/i.test(p))return 'Helpful to include: sector, location, turnover range, timescale.';
      return '';
    }
    function syncPrompt(){
      var p=purposeEl?purposeEl.value:'', t=promptFor(p);
      if(msg)msg.placeholder=defaultPh;
      if(hint){hint.hidden=!t;hint.textContent=t}
    }
    if(purposeEl)purposeEl.addEventListener('change',syncPrompt);
    syncPrompt();
    function show(n, scroll){step=n;steps.forEach(function(s){s.hidden=+s.dataset.step!==n});prog.forEach(function(p,i){p.classList.toggle('on',i<n)});
      if(scroll===false)return;
      var top=form.getBoundingClientRect().top+scrollY-110;if(scrollY>top)scrollTo({top:top,behavior:'smooth'});}
    function err(f,m){var w=form.querySelector('[data-f='+f+']');w.classList.toggle('bad',!!m);w.querySelector('.err').textContent=m||''}
    function v1(){var ok=!!form.querySelector('input[name=organisation]:checked');form.querySelector('#e-company').textContent=ok?'':'Please choose a company.';return ok}
    function v2(){var ok=true,g=function(n){return form.elements[n].value.trim()};
      if(g('name').length<2){err('name','Please enter your name.');ok=false}else err('name');
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(g('email'))){err('email','Please enter a valid email.');ok=false}else err('email');
      if(g('phone')&&!/^[+()\d\s-]{7,20}$/.test(g('phone'))){err('phone','Please check the phone number.');ok=false}else err('phone');
      if(!g('purpose')){err('purpose','Please choose a purpose.');ok=false}else err('purpose');
      if(g('message').length<10){err('message','Please add a few words about your enquiry.');ok=false}else err('message');
      return ok}
    function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
    function fillReview(){var e=form.elements,rows=[['Company',form.querySelector('input[name=organisation]:checked').value],['Name',e.name.value],['Email',e.email.value],['Phone',e.phone.value||'Not given'],['Purpose',e.purpose.value],['Message',e.message.value]];
      form.querySelector('.review').innerHTML=rows.map(function(r){return '<div><dt>'+r[0]+'</dt><dd>'+esc(r[1].trim())+'</dd></div>'}).join('')}
    form.addEventListener('click',function(ev){var b=ev.target.closest('[data-go]');if(!b)return;var to=+b.dataset.go;
      if(to>step){if(step===1&&!v1())return;if(step===2&&!v2())return}
      if(to===3)fillReview();show(to)});
    form.addEventListener('submit',function(ev){ev.preventDefault();if(!v1()||!v2()){show(!v1()?1:2);return}
      var e=form.elements,sub=form.querySelector('[type=submit]'),box=form.querySelector('.form-error');box.hidden=true;
      if(e._honey.value)return;
      var organisation=form.querySelector('input[name=organisation]:checked').value;
      var data={name:e.name.value.trim(),email:e.email.value.trim(),phone:e.phone.value.trim(),organisation:organisation,purpose:e.purpose.value,message:e.message.value.trim(),_honey:''};
      sub.disabled=true;sub.textContent='Sending…';
      var endpoint=(C.form&&C.form.endpoint)||'https://os.saarholdings.co.uk/api/public/enquiry';
      var signal=(typeof AbortSignal!=='undefined'&&AbortSignal.timeout)?AbortSignal.timeout(20000):undefined;
      fetch(endpoint,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(data),signal:signal})
      .then(function(r){return r.text().then(function(text){
        var j=null;try{j=JSON.parse(text)}catch(e){}
        if(j&&(j.ok===true||j.success===true||String(j.ok)==='true'||String(j.success)==='true')){show(4);prog.forEach(function(p){p.classList.add('on')});return}
        throw new Error((j&&j.message)||'error');
      })})
      .catch(function(err){
        var msg=(err&&err.message)||'';
        var offline=/Failed to fetch|NetworkError|Load failed|aborted|Timeout|timed out/i.test(msg);
        var html=offline
          ?'Your enquiry could not be sent just now, so no confirmation email was sent. Please email <a href="mailto:director@saarholdings.co.uk">director@saarholdings.co.uk</a> or call <a href="tel:+447359574175">+44 7359 574175</a>.'
          :'Sorry, your enquiry could not be sent just now'+(msg&&msg!=='error'?' ('+esc(msg)+')':'')+'. Please email <a href="mailto:director@saarholdings.co.uk">director@saarholdings.co.uk</a> or call <a href="tel:+447359574175">+44 7359 574175</a>.';
        box.hidden=false;box.innerHTML=html;sub.disabled=false;sub.textContent='Submit enquiry';
      });
    });
    show(partnerArrival?2:1,false);
  }
  var y=d.getElementById('yr');if(y)y.textContent=new Date().getFullYear();

  /* pathways interactive: capability tiles, process steps, acquisitions timeline */
  (function(){
    var tiles=[].slice.call(d.querySelectorAll('.take-tile')), td=d.getElementById('take-detail');
    if(tiles.length&&td){
      var tic=td.querySelector('.tk-ic'), tb=td.querySelector('b'), ts=td.querySelector('p span');
      tiles.forEach(function(t){
        t.addEventListener('click',function(){
          var was=t.getAttribute('aria-pressed')==='true';
          tiles.forEach(function(o){o.setAttribute('aria-pressed','false')});
          if(was){td.classList.remove('on');return}
          t.setAttribute('aria-pressed','true');
          td.className='take-detail';
          ['c-amber','c-blue','c-green','c-violet'].forEach(function(c){if(t.classList.contains(c))td.classList.add(c)});
          tb.textContent=t.dataset.title; ts.textContent=t.dataset.detail;
          td.classList.add('on');
        });
      });
    }
    var steps=[].slice.call(d.querySelectorAll('.flow-btn')), fd=d.getElementById('flow-detail'), flow=d.querySelector('.flow');
    if(steps.length&&fd&&flow){
      var prog=flow.querySelector('.flow-prog'), fk=fd.querySelector('.fd-k'), fp=fd.querySelector('p');
      var vertical=function(){return window.matchMedia('(max-width:960px)').matches};
      function setProg(i){
        if(!prog)return;
        var n=steps.length, frac=n>1?i/(n-1):1;
        if(vertical()){prog.style.width='';prog.style.height='calc((100% - 20px) * '+frac+')'}
        else{prog.style.height='';prog.style.width='calc(80% * '+frac+')'}
      }
      var cur=0;
      function select(i){
        cur=i;
        steps.forEach(function(b,j){b.setAttribute('aria-pressed',j===i?'true':'false');b.parentNode.classList.toggle('sel',j===i)});
        var li=steps[i].parentNode, tone=(li.className.match(/ft-\d/)||['ft-1'])[0];
        fd.className='flow-detail '+tone;
        fk.textContent=steps[i].dataset.title; fp.textContent=steps[i].dataset.detail;
        void fd.offsetWidth; fd.classList.add('swap');
        setProg(i);
      }
      steps.forEach(function(b,i){
        b.addEventListener('click',function(){select(i)});
        b.addEventListener('keydown',function(e){
          var k=e.key,j=null;
          if(k==='ArrowRight'||k==='ArrowDown')j=(i+1)%steps.length;
          else if(k==='ArrowLeft'||k==='ArrowUp')j=(i-1+steps.length)%steps.length;
          else if(k==='Home')j=0; else if(k==='End')j=steps.length-1;
          if(j!==null){e.preventDefault();select(j);steps[j].focus()}
        });
      });
      window.addEventListener('resize',function(){setProg(cur)});
      select(0);
      if(location.hash==='#grow'){var g=d.getElementById('grow');if(g){var gi=steps.indexOf(g.querySelector('.flow-btn'));if(gi>=0)select(gi)}}
    }
    var tls=[].slice.call(d.querySelectorAll('.tl-btn'));
    tls.forEach(function(b){
      b.addEventListener('click',function(){
        var open=b.getAttribute('aria-expanded')==='true';
        b.setAttribute('aria-expanded',open?'false':'true');
        b.closest('li').classList.toggle('open',!open);
      });
    });
  })();

  /* ===== v3 motion (23 Dec 2026): nav height, scroll progress, staggered reveals, hero parallax, card depth ===== */
  (function(){
    var root=d.documentElement, reduce=matchMedia('(prefers-reduced-motion: reduce)');
    /* expose sticky header height for section framing */
    function navH(){if(nav)root.style.setProperty('--navh',Math.round(nav.getBoundingClientRect().height)+'px')}
    navH();addEventListener('resize',navH,{passive:true});addEventListener('load',navH);

    /* scroll progress line on the header's bottom edge */
    var prog=null;
    if(nav){prog=d.createElement('span');prog.className='scroll-prog';prog.setAttribute('aria-hidden','true');nav.appendChild(prog)}

    /* staggered scroll reveals: section headings + existing .reveal items, 60ms per sibling */
    var heads=[].slice.call(d.querySelectorAll('main .sec-head, main .split > div:first-child:not(.reveal)'));
    heads.forEach(function(h){if(!h.classList.contains('reveal'))h.classList.add('rv-head')});
    d.querySelectorAll('.reveal').forEach(function(el){
      var p=el.parentNode, sibs=[].slice.call(p.children).filter(function(c){return c.classList&&c.classList.contains('reveal')});
      var i=sibs.indexOf(el); if(i>0)el.style.setProperty('--rv-d',Math.min(i,8)*60+'ms');
    });
    if('IntersectionObserver' in window){
      var ho=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');ho.unobserve(e.target)}})},{threshold:.1,rootMargin:'0px 0px -4% 0px'});
      heads.forEach(function(h){ho.observe(h)});
    } else heads.forEach(function(h){h.classList.add('in')});
    /* safety net: nothing may stay hidden (e.g. observer never fires, print, deep links) */
    setTimeout(function(){
      var vh=innerHeight;
      d.querySelectorAll('.reveal:not(.in),.rv-head:not(.in)').forEach(function(el){var r=el.getBoundingClientRect();if(r.top<vh&&r.bottom>0)el.classList.add('in')});
    },2500);
    addEventListener('beforeprint',function(){root.classList.add('rv-safe')});

    /* hero backdrop parallax + progress, one rAF per scroll */
    var media=d.querySelector('.hero .hero-media'), ticking=false;
    function frame(){
      ticking=false;
      var y=scrollY||root.scrollTop||0, max=root.scrollHeight-innerHeight;
      if(prog)prog.style.setProperty('--sp',max>0?Math.min(1,Math.max(0,y/max)).toFixed(4):0);
      if(media&&!reduce.matches&&innerWidth>=1024){var h=media.parentNode.offsetHeight||innerHeight;var off=Math.min(y,h)*0.18;media.style.transform='translate3d(0,'+off.toFixed(1)+'px,0) scale('+(1+Math.min(y,h)/h*0.04).toFixed(4)+')'}
      else if(media)media.style.transform='';
    }
    function req(){if(!ticking){ticking=true;requestAnimationFrame(frame)}}
    addEventListener('scroll',req,{passive:true});addEventListener('resize',req,{passive:true});frame();

    /* pointer-tracking sheen and subtle 3D lift on key cards */
    var fine=matchMedia('(hover:hover) and (pointer:fine)');
    if(fine.matches&&!reduce.matches){
      if(d.body.classList.contains('page-form')||d.body.classList.contains('page-doc'))return;
      var sel='.card:not(.intake-card):not(.form-card):not(.no-tilt),.metric,.fact,.take .take-tile,.choice,#intelligence .dark,.proj';
      d.querySelectorAll(sel).forEach(function(c){
        c.classList.add('sheen');
        var raf=0,ev=null;
        c.addEventListener('pointerenter',function(){c.classList.add('sheen-on','tilting')});
        c.addEventListener('pointermove',function(e){ev=e;if(raf)return;raf=requestAnimationFrame(function(){
          raf=0;var r=c.getBoundingClientRect();var px=(ev.clientX-r.left)/r.width,py=(ev.clientY-r.top)/r.height;
          c.style.setProperty('--mx',(px*100).toFixed(1)+'%');c.style.setProperty('--my',(py*100).toFixed(1)+'%');
          var ry=((px-.5)*6).toFixed(2),rx=((.5-py)*6).toFixed(2);
          c.style.transform='perspective(1000px) rotateX('+Math.max(-3,Math.min(3,rx))+'deg) rotateY('+Math.max(-3,Math.min(3,ry))+'deg) translateY(-4px)';
        })});
        c.addEventListener('pointerleave',function(){c.classList.remove('sheen-on');c.style.transform='';setTimeout(function(){c.classList.remove('tilting')},300)});
      });
    }
  })();

  /* ===== v5 (24 Dec 2026): Board & Leadership person cards open a profile sheet ===== */
  (function(){
    var sheet=d.getElementById('profile-sheet');
    var cards=[].slice.call(d.querySelectorAll('.person-card[aria-controls="profile-sheet"]'));
    if(!sheet||!cards.length)return;
    var panel=sheet.querySelector('.psheet-panel'), media=sheet.querySelector('.psheet-media'),
        roleEl=sheet.querySelector('.psheet-body .role'), nameEl=sheet.querySelector('#psheet-name'),
        bioEl=sheet.querySelector('.psheet-bio'), chipsEl=sheet.querySelector('.psheet-body .chips'),
        linksEl=sheet.querySelector('.psheet-links'), xBtn=sheet.querySelector('.psheet-x'), last=null, closeT=null, lockY=0, pushedHash=false, closing=false, prevRestoration=null;
    function pageScroll(){
      return window.scrollY||window.pageYOffset||d.documentElement.scrollTop||d.body.scrollTop||0;
    }
    function restoreScroll(y){
      var root=d.documentElement;
      root.style.scrollBehavior='auto';
      window.scrollTo(0,y);
      root.scrollTop=y;
      if(d.body)d.body.scrollTop=y;
      if(Math.abs(pageScroll()-y)>1)window.scrollTo(0,y);
    }
    function cardFromHash(){
      var id=(location.hash||'').replace(/^#/,'');
      if(!id)return null;
      for(var i=0;i<cards.length;i++)if(cards[i].id===id)return cards[i];
      return null;
    }
    function sheetUrl(id){
      return location.pathname+location.search+(id?'#'+id:'');
    }
    function fitSheet(){
      if(sheet.hidden)return;
      var vv=window.visualViewport;
      if(!vv)return;
      sheet.style.top=vv.offsetTop+'px';
      sheet.style.left=vv.offsetLeft+'px';
      sheet.style.width=vv.width+'px';
      sheet.style.height=vv.height+'px';
      sheet.style.right='auto';
      sheet.style.bottom='auto';
    }
    function clearSheetFit(){
      sheet.style.top=sheet.style.left=sheet.style.width=sheet.style.height=sheet.style.right=sheet.style.bottom='';
    }
    function keepScroll(y){
      restoreScroll(y);
      requestAnimationFrame(function(){restoreScroll(y);requestAnimationFrame(function(){restoreScroll(y)})});
      setTimeout(function(){restoreScroll(y)},0);
      setTimeout(function(){restoreScroll(y)},50);
      setTimeout(function(){restoreScroll(y); d.documentElement.style.scrollBehavior=''},120);
    }
    function lockPage(){
      lockY=pageScroll();
      if('scrollRestoration' in history){
        prevRestoration=history.scrollRestoration;
        history.scrollRestoration='manual';
      }
      d.documentElement.classList.add('psheet-lock');
      d.body.style.top='-'+lockY+'px';
    }
    function unlockPage(){
      var y=lockY;
      d.documentElement.classList.remove('psheet-lock');
      d.body.style.top='';
      void d.body.offsetHeight;
      keepScroll(y);
      if(prevRestoration){history.scrollRestoration=prevRestoration;prevRestoration=null}
    }
    function open(card, fromHash){
      if(!card)return;
      clearTimeout(closeT);
      closing=false;
      var pic=card.querySelector('.pic picture')||card.querySelector('.pic');
      media.innerHTML=''; if(pic){var cp=pic.cloneNode(true);cp.querySelectorAll('img').forEach(function(i){i.loading='eager';i.removeAttribute('id')});media.appendChild(cp)}
      var r=card.querySelector('.role'); roleEl.textContent=r?r.textContent:'';
      var n=card.querySelector('h2,h3'); nameEl.textContent=n?n.textContent:'';
      bioEl.innerHTML=''; linksEl.innerHTML='';
      var tpl=card.querySelector('template.profile-detail');
      if(tpl){var frag=tpl.content.cloneNode(true);var cta=frag.querySelector('.cta-row');if(cta)linksEl.appendChild(cta);bioEl.appendChild(frag)}
      var chips=card.querySelector('.chips'); chipsEl.innerHTML=chips?chips.innerHTML:''; chipsEl.hidden=!chips;
      last=card; sheet.hidden=false; lockPage(); fitSheet(); panel.scrollTop=0;
      if(!fromHash&&card.id&&location.hash!=='#'+card.id){
        history.pushState({psheet:card.id},'',sheetUrl(card.id));
        pushedHash=true;
      }
      function showSheet(){if(!sheet.hidden){sheet.classList.add('open'); fitSheet()}}
      requestAnimationFrame(function(){requestAnimationFrame(showSheet)});
      setTimeout(showSheet,40);
      setTimeout(function(){xBtn.focus({preventScroll:true})},60);
    }
    function close(fromHistory){
      if(sheet.hidden||closing)return;
      closing=true;
      sheet.classList.remove('open'); unlockPage();
      closeT=setTimeout(function(){sheet.hidden=true; clearSheetFit(); restoreScroll(lockY); closing=false},340);
      if(last){try{last.focus({preventScroll:true})}catch(e){} last=null}
      if(!fromHistory){
        pushedHash=false;
        if(location.hash)history.replaceState(history.state,'',sheetUrl(''));
      }else pushedHash=false;
    }
    function openFromHash(){
      var card=cardFromHash();
      if(!card)return;
      if(!sheet.hidden&&last===card){sheet.classList.add('open'); fitSheet(); return}
      open(card,true);
    }
    if(window.visualViewport){
      window.visualViewport.addEventListener('resize',fitSheet);
      window.visualViewport.addEventListener('scroll',fitSheet);
    }
    cards.forEach(function(card){
      card.addEventListener('click',function(e){if(e.target.closest('a'))return;open(card)});
      card.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '||e.key==='Spacebar'){e.preventDefault();open(card)}});
    });
    sheet.addEventListener('click',function(e){
      var closer=e.target.closest('[data-close]');
      if(!closer)return;
      if(closer.tagName==='A')e.preventDefault();
      close();
    });
    d.addEventListener('keydown',function(e){
      if(sheet.hidden)return;
      if(e.key==='Escape'){e.preventDefault();close();return}
      if(e.key==='Tab'){
        var f=[].slice.call(panel.querySelectorAll('a[href],button:not([disabled]),[tabindex]:not([tabindex="-1"])')).filter(function(el){return el.offsetParent!==null});
        if(!f.length){e.preventDefault();panel.focus();return}
        var first=f[0],lastF=f[f.length-1];
        if(e.shiftKey&&(d.activeElement===first||d.activeElement===panel)){e.preventDefault();lastF.focus()}
        else if(!e.shiftKey&&d.activeElement===lastF){e.preventDefault();first.focus()}
      }
    });
    window.addEventListener('popstate',function(){
      var card=cardFromHash();
      if(card)open(card,true);
      else{
        if(!sheet.hidden)close(true);
        keepScroll(lockY);
      }
    });
    window.addEventListener('hashchange',function(){
      var card=cardFromHash();
      if(card)openFromHash();
      else if(!sheet.hidden)close(true);
    });
    if(cardFromHash()){
      requestAnimationFrame(function(){requestAnimationFrame(openFromHash)});
      window.addEventListener('load',openFromHash);
    }
  })();
})();
