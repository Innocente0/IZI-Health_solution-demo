const express = require('express');
const router = express.Router();
function routeSymptoms(text){
 const s = text.toLowerCase();
 if(s.includes('chest') || s.includes('heart') || s.includes('blood pressure')) return 'Cardiologist';
 if(s.includes('sugar') || s.includes('diabetes') || s.includes('glucose')) return 'Endocrinologist or NCD clinic';
 if(s.includes('breath') || s.includes('asthma') || s.includes('cough')) return 'Pulmonologist or General Practitioner';
 if(s.includes('pregnan') || s.includes('maternity')) return 'Gynecologist or maternity clinic';
 if(s.includes('severe') || s.includes('unconscious') || s.includes('bleeding')) return 'Emergency care immediately';
 return 'General Practitioner';
}
router.post('/', (req,res)=> {
 const message = req.body.message || '';
 res.json({
   user_message: message,
   suggested_care_direction: routeSymptoms(message),
   safety_note: 'IZI Health provides navigation support only. It does not diagnose, prescribe medication, or replace a licensed healthcare professional.'
 });
});
module.exports = router;
