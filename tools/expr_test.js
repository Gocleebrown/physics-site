const load=require('./harness.js');
const h=load('../scripts');
const m=(kw,ans)=>h.run(`matchesKeywordGroups(${JSON.stringify([[kw]])},${JSON.stringify(ans)},0)`);
const T=[['expr:2u-w','2U − W',1],['expr:2u-w','-W + 2U',1],['expr:2u-w','Q = 2U-W',1],['expr:2u-w','(4U-2W)/2',1],['expr:2u-w','2U + W',0],['expr:2u-w','W - 2U',0],['expr:2u-w','2U',0],['expr:2u-w','2u-w joules',0],['expr:2u-w','2 u - w',1],['expr:3pv/2','1.5pV',1],['expr:3pv/2','3pV/2',1],['expr:3pv/2','(3/2)pV',1],['expr:3pv/2','3/2 p x V',1],['expr:3pv/2','3pV',0],['expr:3bt/(2a)','3BT/(2A)',1],['expr:3bt/(2a)','3BT/2A',1],['expr:3bt/(2a)','3BT/2*A',0],['expr:3bt/(2a)','3BTA/2',0],['expr:2u-w','',0],['expr:2u-w','no idea',0],['expr:u^2','U²',1],['expr:u^2','2U',0],['expr:u^2','u*u',1],['expr:-u','−U',1],['expr:-u','U',0],['expr:0','0',1],['expr:0','zero',0]];
let bad=0;for(const [k,a,e] of T){const r=!!m(k,a);if(r!==!!e){bad++;console.log('FAIL',k,JSON.stringify(a),r)}}console.log('expr tests failed:',bad,'of',T.length);
const T2=[['expr:2u-w','compression 2u-w',0],['expr:2u-w','thermal energy = 2U - W; cooling: -U',1],['expr:-u','2U - W and -U',1],['expr:2u-w','-U and 2U+W',0],['expr:e/b','v = E ÷ B',1],['expr:e/b','v = B/E',0],['expr:e/b','E/B',1]];
let bad2=0;for(const [k,a,e] of T2){const r=!!m(k,a);if(r!==!!e){bad2++;console.log('FAIL2',k,JSON.stringify(a),r)}}console.log('segment tests failed:',bad2,'of',T2.length);
const T3=[['expr:2u-w','(a) 2U - W (b) -U',1],['expr:-u','(a) 2U - W (b) -U',1],['expr:2u-w','(a) 2U + W (b) -U',0],['expr:a+b','(a) a+b',0]];
let bad3=0;for(const [k,a,e] of T3){const r=!!m(k,a);if(r!==!!e){bad3++;console.log('FAIL3',k,JSON.stringify(a),r)}}console.log('label tests failed:',bad3,'of',T3.length);
