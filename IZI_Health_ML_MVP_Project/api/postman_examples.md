# IZI Health API Test Examples

Base URL: `http://localhost:5000`

## Facility Search
`GET /api/facilities?q=diabetes`

## Facility Profile
`GET /api/facilities/1`

## Chatbot Navigation
`POST /api/chatbot`
```json
{"message":"I have high blood sugar and feel very tired"}
```

## Health Log
`POST /api/health-logs`
```json
{"user_id":1,"type":"blood_glucose","value":145,"unit":"mg/dL","notes":"Before breakfast"}
```
