const express = require('express');
const router = express.Router();
let logs = [];
router.post('/', (req,res)=> {
 const log = {id: logs.length + 1, created_at: new Date().toISOString(), ...req.body};
 logs.push(log);
 res.status(201).json({message:'Health log saved', log});
});
router.get('/', (req,res)=> res.json(logs));
module.exports = router;
