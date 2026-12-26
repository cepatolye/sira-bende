const Y=new Set(["icerik/sinav-yapisi.json","icerik/deneme-02.json"]),F=window.fetch;window.fetch=(u,a)=>F(typeof u==='string'&&/^(icerik|video)\//.test(u)&&!Y.has(u)?'../../../'+u:u,a);
