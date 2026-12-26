const Y=new Set(["icerik/deneme-02.json","icerik/sinav-yapisi.json"]),F=window.fetch;window.fetch=(u,a)=>F(typeof u==='string'&&/^(icerik|video)\//.test(u)&&!Y.has(u)?'../../../'+u:u,a);
