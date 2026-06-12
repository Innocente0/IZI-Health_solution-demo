const express = require('express');
const router = express.Router();
const facilities = [
 {id:1,name:'King Faisal Hospital',district:'Gasabo',services:['Cardiology','Diabetes care','Emergency'],specialists:['Cardiologist','Endocrinologist'],insurance:['RSSB','Private']},
 {id:2,name:'CHUK',district:'Nyarugenge',services:['Emergency','Internal medicine','Laboratory'],specialists:['General Practitioner','Internal Medicine'],insurance:['RSSB','MMI','Private']},
 {id:3,name:'Kibagabaga Hospital',district:'Gasabo',services:['NCD clinic','Maternity','Laboratory'],specialists:['General Practitioner','Internal Medicine'],insurance:['RSSB','Private']}
];
router.get('/', (req,res)=> {
 const q = (req.query.q || '').toLowerCase();
 const result = facilities.filter(f => !q || JSON.stringify(f).toLowerCase().includes(q));
 res.json(result);
});
router.get('/:id', (req,res)=> {
 const facility = facilities.find(f => f.id === Number(req.params.id));
 if(!facility) return res.status(404).json({error:'Facility not found'});
 res.json(facility);
});
module.exports = router;
