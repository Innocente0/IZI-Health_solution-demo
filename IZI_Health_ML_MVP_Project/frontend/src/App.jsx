import React,{useState} from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';
const facilities=[
 {name:'King Faisal Hospital',district:'Gasabo',services:'Cardiology, Diabetes care, Emergency',specialists:'Cardiologist, Endocrinologist',insurance:'RSSB, Private'},
 {name:'CHUK',district:'Nyarugenge',services:'Emergency, Internal medicine, Laboratory',specialists:'General Practitioner, Internal Medicine',insurance:'RSSB, MMI, Private'},
 {name:'Kibagabaga Hospital',district:'Gasabo',services:'Maternity, Laboratory',specialists:'General Practitioner, Internal Medicine',insurance:'RSSB, Private'}
];
function specialist(text){const s=text.toLowerCase(); if(s.includes('sugar')||s.includes('diabetes'))return 'Endocrinologist or NCD clinic'; if(s.includes('chest')||s.includes('pressure'))return 'Cardiologist'; if(s.includes('breath')||s.includes('cough'))return 'Pulmonologist or General Practitioner'; return 'General Practitioner';}
function App(){const [q,setQ]=useState(''); const [msg,setMsg]=useState('I have high blood sugar and fatigue'); const [reply,setReply]=useState(''); const list=facilities.filter(f=>JSON.stringify(f).toLowerCase().includes(q.toLowerCase())); return <main>
<header><h1>IZI Health</h1><p>Healthcare navigation and NCD care support for Kigali, Rwanda</p></header>
<nav><a href="#search">Search Facilities</a><a href="#chatbot">Chatbot</a><a href="#ncd">NCD Tracker</a><a href="#admin">Admin</a></nav>
<section className="hero"><h2>Find the right care faster</h2><p>Search verified facilities, view services, and receive safe symptom-to-specialist guidance. This prototype does not diagnose or prescribe medication.</p><button onClick={()=>document.getElementById('search').scrollIntoView()}>Start Search</button></section>
<section id="search" className="card"><h2>Facility Search</h2><input placeholder="Search by service, district, specialist, insurance..." value={q} onChange={e=>setQ(e.target.value)}/>{list.map(f=><div className="facility" key={f.name}><h3>{f.name}</h3><p><b>District:</b> {f.district}</p><p><b>Services:</b> {f.services}</p><p><b>Specialists:</b> {f.specialists}</p><p><b>Insurance:</b> {f.insurance}</p></div>)}</section>
<section id="chatbot" className="card"><h2>Chatbot Navigation</h2><textarea value={msg} onChange={e=>setMsg(e.target.value)} /><button onClick={()=>setReply(specialist(msg))}>Get Guidance</button>{reply&&<p className="answer"><b>Suggested care direction:</b> {reply}<br/><small>Safety note: navigation support only, not diagnosis.</small></p>}</section>
<section id="ncd" className="card"><h2>NCD Care Tracker</h2><div className="grid"><input placeholder="Blood glucose e.g. 145 mg/dL"/><input placeholder="Medication taken? Yes/No"/><input placeholder="Warning signs or notes"/></div><button>Save Log</button></section>
<section id="admin" className="card"><h2>Admin Dashboard Mockup</h2><p>Admin can add, edit, and verify facility profiles before users see them.</p></section>
<footer>IZI Health MVP - Initial Software Product</footer>
</main>}
createRoot(document.getElementById('root')).render(<App/>);
