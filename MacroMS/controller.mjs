import express from 'express'
import asyncHandler from 'express-async-handler'
import calculateMacros from './model.mjs'

const app = express()
app.use(express.json())
const PORT = 3001

app.post('/macro', asyncHandler(async(req, res)=>{
    if (req.body.weight && req.body.activity && req.body.goal){
        res.status(200)
        res.json(calculateMacros(req.body.weight, req.body.activity, req.body.goal))
    } else {
        res.status = (400)
        res.json({"Error": "Invalid request"})
    }
}))

app.listen(PORT, async () => {
    console.log(`Server listening on port ${PORT}...`);
});
