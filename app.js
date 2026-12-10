(function(){
  var d=document, root=d.documentElement;
  var reduz=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!reduz && 'IntersectionObserver' in window){
    root.classList.add('js');
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12});
    d.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
  }

  // topo ao rolar
  var topo=d.getElementById('topo');
  function rola(){topo&&topo.classList.toggle('rola',window.scrollY>40)}
  rola(); window.addEventListener('scroll',rola,{passive:true});

  // menu mobile
  var b=d.getElementById('burger'), m=d.getElementById('menu');
  if(b&&m){
    b.addEventListener('click',function(){var a=m.classList.toggle('aberto');b.setAttribute('aria-expanded',a);b.setAttribute('aria-label',a?'Fechar menu':'Abrir menu')});
    m.addEventListener('click',function(e){if(e.target.tagName==='A'){m.classList.remove('aberto');b.setAttribute('aria-expanded','false')}});
  }

  // cookie
  var ck=d.getElementById('cookie');
  try{
    if(ck&&!localStorage.getItem('dg3d-cookie')){ck.hidden=false}
    var ok=d.getElementById('cookie-ok');
    if(ok)ok.addEventListener('click',function(){localStorage.setItem('dg3d-cookie','1');ck.hidden=true});
  }catch(e){if(ck)ck.hidden=true}

  // número no formato brasileiro
  function num(v){
    v=String(v||'').trim().replace(/\s/g,'');
    if(!v)return 0;
    if(v.indexOf(',')>-1)v=v.replace(/\./g,'').replace(',','.');
    var n=parseFloat(v);return isFinite(n)&&n>0?n:0;
  }
  var brl=new Intl.NumberFormat('pt-BR',{style:'currency',currency:'BRL'});
  var nf=new Intl.NumberFormat('pt-BR',{maximumFractionDigits:2});

  // calculadora
  var f=d.getElementById('calc');
  if(f){
    var preco=parseFloat(f.dataset.preco)||0, modo='lxa';
    var L=d.getElementById('c-larg'),A=d.getElementById('c-alt'),M=d.getElementById('c-m2'),X=d.getElementById('c-extra'),MO=d.getElementById('c-modelo');
    var ra=d.getElementById('r-area'),rt=d.getElementById('r-total'),er=d.getElementById('r-erro'),bw=d.getElementById('r-wa');
    f.addEventListener('submit',function(e){e.preventDefault()});
    f.querySelectorAll('.calc-modo button').forEach(function(btn){
      btn.addEventListener('click',function(){
        modo=btn.dataset.modo;
        f.querySelectorAll('.calc-modo button').forEach(function(x){var on=x===btn;x.classList.toggle('on',on);x.setAttribute('aria-selected',on)});
        d.getElementById('campos-lxa').hidden=modo!=='lxa';
        d.getElementById('campos-m2').hidden=modo!=='m2';
        calc();
      });
    });
    function calc(){
      var base=modo==='lxa'?num(L.value)*num(A.value):num(M.value);
      var tot=base+num(X.value), msg='';
      var vals=[L.value,A.value,M.value,X.value].join('');
      if(modo==='lxa'&&(num(L.value)>60||num(A.value)>20))msg='Confira as medidas: use metros (ex.: 4,5).';
      else if(tot>2000)msg='Para áreas acima de 2.000 m², fale direto com a gente.';
      er.hidden=!msg; er.textContent=msg;
      if(msg){tot=0}
      var total=tot*preco;
      ra.textContent=nf.format(tot)+' m²';
      rt.textContent=brl.format(total);
      var txt='Olá! Usei a calculadora do site da Dourado Gesso 3D.';
      if(tot>0){
        txt+='\n\nModelo: '+MO.value+'\nÁrea: '+nf.format(tot)+' m²\nEstimativa: '+brl.format(total)+' (R$ '+preco+',00/m²)\n\nGostaria de confirmar o orçamento.';
      } else txt+=' Gostaria de pedir um orçamento de gesso 3D.';
      bw.href=f.dataset.wa+'?text='+encodeURIComponent(txt);
    }
    f.addEventListener('input',calc); calc();
  }

  // formulário de contato -> WhatsApp
  var fc=d.getElementById('form-contato');
  if(fc){
    fc.addEventListener('submit',function(e){
      e.preventDefault();
      var n=d.getElementById('f-nome'),c=d.getElementById('f-cidade'),mg=d.getElementById('f-msg'),ok=d.getElementById('f-ok'),er=d.getElementById('f-erro');
      var msg='';
      if(!n.value.trim())msg='Informe seu nome.';
      else if(!ok.checked)msg='Marque a concordância com a Política de Privacidade.';
      er.hidden=!msg; er.textContent=msg;
      if(msg){return}
      var t='Olá! Meu nome é '+n.value.trim()+'.'+(c.value.trim()?'\nCidade/bairro: '+c.value.trim():'')+(mg.value.trim()?'\n\n'+mg.value.trim():'\n\nGostaria de um orçamento de gesso 3D.');
      window.open(fc.dataset.wa+'?text='+encodeURIComponent(t),'_blank','noopener');
    });
  }
})();
