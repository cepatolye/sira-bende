// Kendi çizdiğimiz simgeler: 24 x 24, tek kalınlıkta kalem çizgisi. Renk çevresinden gelir (currentColor).
const S={
  // dersler
  matematik:'M4 20V4l16 16zM8 16v-4l4 4zM4 9h2M4 13h2',
  turkce:'M10 7C6.500 8.500 5 10.500 5 14v3h5.500v-5H7.500c.2-1.800 1-2.800 3-3.600zM19 7c-3.500 1.500-5 3.500-5 7v3h5.500v-5h-3c.2-1.800 1-2.800 3-3.600z',
  fen:'M9 3h6M10 3v6L5 18.500A1.700 1.700 0 0 0 6.500 21h11a1.700 1.700 0 0 0 1.500-2.500L14 9V3M7.500 15h9M11 18h.01',
  inkilap:'M5 21V3M5 4c4.500-2.500 8 2 14 0v9c-6 2-9.500-2.500-14 0',
  din:'M12 8c-2-2-5-2.500-8-2v8c3-.5 6 0 8 2 2-2 5-2.500 8-2V6c-3-.5-6 0-8 2zM12 8v8M7 21l5-4 5 4',
  ingilizce:'M3 18L8 5l5 13M4.800 13.500h6.400M20.500 18v-7M20.500 14.500a3 3 0 1 0 0 1.500',
  // menü
  bugun:'M4 5h16v15H4zM4 10h16M8 3v4M16 3v4M9 15l2 2 4-4',
  konular:'M4 5c3-1.500 6-1 8 1 2-2 5-2.500 8-1v14c-3-1.500-6-1-8 1-2-2-5-2.500-8-1zM12 6v14',
  denemeler:'M6 3h12v18H6zM9 8h.01M12 8h3M9 12h.01M12 12h3M9 16h.01M12 16h3',
  defter:'M7 3h12v18H7zM7 8H4M7 12H4M7 16H4M11 8h5M11 12h5',
  yol:'M5 21c0-5 14-5 14-10S9 8 9 3M12 3H6',
  // işler
  tuzak:'M12 4l9 16H3zM12 10v4M12 17v.01',
  foto:'M4 8h4l2-3h4l2 3h4v11H4zM12 10.500a3 3 0 1 0 0 6 3 3 0 0 0 0-6',
  hap:'M12 3a6 6 0 0 0-3.500 11v3h7v-3A6 6 0 0 0 12 3zM9.500 20.500h5',
  ara:'M10.500 4a6.500 6.500 0 1 0 0 13 6.500 6.500 0 0 0 0-13M15.500 15.500L21 21',
  oynat:'M8 5l11 7-11 7z',
  bastan:'M4 20h5v-5h5v-5h5V5',
  karisik:'M4 7h4l8 10h4M4 17h4l2.500-3M13.500 10L16 7h4M18 4.500L20.500 7 18 9.500M18 14.500L20.500 17 18 19.500',
  saat:'M12 5a8 8 0 1 0 0 16 8 8 0 0 0 0-16M12 9v4l3 2M9 2h6',
  gorusme:'M4 5h16v11h-9l-4 4v-4H4zM8 9h8M8 12h5',
  plan:'M4 5h16v15H4zM4 10h16M9 10v10M14.500 10v10M4 15h16M8 3v4M16 3v4',
  hedef:'M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8M12 12h.01',
  insan:'M12 4a3.500 3.500 0 1 0 0 7 3.500 3.500 0 0 0 0-7M5 20c.5-4 3-6 7-6s6.500 2 7 6',
  okul:'M3 10l9-6 9 6M5 10v10h14V10M10 20v-5h4v5',
  soru:'M8 9a4 4 0 1 1 5.500 3.700c-1 .5-1.500 1.200-1.500 2.300M12 19v.01',
  canta:'M4 8h16v12H4zM9 8V5h6v3M4 13h16M12 12v2',
  aile:'M8 5a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5M16.500 8a2 2 0 1 0 0 4 2 2 0 0 0 0-4M3 19c.3-4 2-6 5-6s4.700 2 5 6M14.500 14.500c3-.8 5.500.8 6 4.500',
  mektup:'M3 6h18v13H3zM3 7l9 7 9-7',
  ayar:'M4 7h9M17 7h3M15 5v4M4 12h3M11 12h9M9 10v4M4 17h7M15 17h5M13 15v4',
  yazi:'M4 20l1.500-5L16 4.500l3.500 3.500L9 18.500zM13.500 7l3.500 3.500',
  not:'M5 4h14v12l-4 4H5zM15 20v-4h4M8 9h8M8 13h4',
  paylas:'M12 3v12M8 7l4-4 4 4M5 12v8h14v-8',
  sinav:'M5 3h10l4 4v14H5zM9 13l2 2 4-4',
  yol2:'M7 21h10M12 21V4M12 5h6l2 2-2 2h-6M12 11H7l-2 2 2 2h5',
  video:'M8 3h8v18H8zM11 9l3 2.500-3 2.500z',
  geri:'M15 5l-7 7 7 7',ileri:'M9 5l7 7-7 7'};
export const simge=(ad,c='')=>`<svg class="simge ${c}" viewBox="0 0 24 24" aria-hidden="true"><path d="${S[ad]||S.not}"/></svg>`;
export const SIMGELER=Object.keys(S);
