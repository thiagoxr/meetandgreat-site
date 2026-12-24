(function(){
  var KEY="mg_consent";
  function update(v){
    if(typeof gtag==="function"){
      var s=v==="granted"?"granted":"denied";
      gtag("consent","update",{analytics_storage:s,ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    }
  }
  var saved=null;try{saved=localStorage.getItem(KEY);}catch(e){}
  if(saved){update(saved);return;}
  var b=document.createElement("div");
  b.className="cookie-banner";b.setAttribute("role","dialog");b.setAttribute("aria-label","Aviso de cookies");
  b.innerHTML='<p>Usamos cookies de medição (Google Analytics) para entender como o site é usado e melhorá-lo. Você pode aceitar ou recusar. Saiba mais na <a href="/privacidade">Política de Privacidade</a>.</p><div class="cookie-actions"><button type="button" class="cookie-refuse">Recusar</button><button type="button" class="cookie-accept">Aceitar</button></div>';
  function choose(v){try{localStorage.setItem(KEY,v);}catch(e){}update(v);b.remove();}
  b.querySelector(".cookie-accept").onclick=function(){choose("granted");};
  b.querySelector(".cookie-refuse").onclick=function(){choose("denied");};
  function show(){document.body.appendChild(b);}
  if(document.body)show();else document.addEventListener("DOMContentLoaded",show);
})();
