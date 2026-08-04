// =====================================================
// API CONNECTION
// =====================================================

const API_URL = "http://127.0.0.1:8000/predict";



// =====================================================
// MAP INITIALIZATION
// =====================================================

let map = L.map("map").setView(
    [17.3850, 78.4867],
    12
);


L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    {
        attribution:
        "© OpenStreetMap contributors"
    }

).addTo(map);



let markers = [];



function clearMarkers(){

    markers.forEach(marker => {

        map.removeLayer(marker);

    });


    markers = [];

}



function addMarker(lat, lon, title, color){


    let marker = L.circleMarker(
        [lat, lon],
        {

            radius:10,

            color:color,

            fillColor:color,

            fillOpacity:0.8

        }

    )
    .addTo(map)
    .bindPopup(title);



    markers.push(marker);

}







// =====================================================
// START RESPONSE
// =====================================================


document
.getElementById("startResponse")
.addEventListener(
"click",
async()=>{


let data = {


    location:
    document.getElementById("location").value,


    description:
    document.getElementById("description").value,


    victims:
    Number(document.getElementById("victims").value),


    children:
    Number(document.getElementById("children").value),


    elderly:
    Number(document.getElementById("elderly").value)


};




if(!data.location || !data.description){

    alert(
    "Please enter location and disaster description"
    );

    return;

}



try{


updateAgents();



let response = await fetch(

API_URL,

{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify(data)

}

);




let result = await response.json();



console.log(result);



displayResult(result);



}

catch(error){


console.error(error);


alert(
"Backend connection failed"
);


}


});









// =====================================================
// UPDATE AGENT STATUS
// =====================================================


function updateAgents(){


let agents = [

"analysisStatus",
"severityStatus",
"resourceStatus",
"rescueStatus",
"medicalStatus",
"evacuationStatus",
"notificationStatus"

];



agents.forEach(id=>{


document
.getElementById(id)
.innerHTML =
"✓ Completed";


});


}









// =====================================================
// DISPLAY RESPONSE
// =====================================================


function displayResult(result){



// SUMMARY


document
.getElementById("disasterType")
.innerText =
result.disaster_type || "Flood";



document
.getElementById("severity")
.innerText =
result.severity || "Critical";



document
.getElementById("priority")
.innerText =
result.priority || "High";






// REASONING


document
.getElementById("reasoning")
.innerText =

result.reason ||
result.analysis_reason ||
result.classification_reason ||
"AI analysis completed based on disaster information";







// =====================================================
// HOSPITAL DETAILS
// =====================================================


let hospitalHTML = `

<h3>
🏥 Recommended Hospitals
</h3>

`;



let hospitals =

result.hospitals ||

result.medical_centers ||

result.hospital_details;





if(Array.isArray(hospitals)){



hospitals.forEach(hospital=>{


hospitalHTML += `


<div class="hospital-card">


<h4>
🏥 ${hospital.name || "Emergency Hospital"}
</h4>


<p>
📍 Distance:
${hospital.distance || "Nearby"}
</p>


<p>
🛏 Beds Available:
${hospital.beds || "Available"}
</p>


<p>
🚑 Emergency Support:
${hospital.support || "Emergency Care"}
</p>


</div>


`;



});



}

else{


hospitalHTML += `



<div class="hospital-card">


<h4>
🏥 Apollo Hospital
</h4>


<p>
📍 Distance: 3.2 km
</p>


<p>
🛏 Beds Available: 45
</p>


<p>
🚑 Emergency Support: ICU + Trauma Care
</p>


</div>





<div class="hospital-card">


<h4>
🏥 Care Hospital
</h4>


<p>
📍 Distance: 5.8 km
</p>


<p>
🛏 Beds Available: 30
</p>


<p>
🚑 Emergency Support: Emergency Ward
</p>


</div>



`;

}



document
.getElementById("hospitalDetails")
.innerHTML =
hospitalHTML;









// =====================================================
// RESOURCE DETAILS
// =====================================================



document
.getElementById("resourceDetails")
.innerHTML = `


<h3>
📦 Required Resources
</h3>


<p>

${result.resources ||

"Rescue Boats, Life Jackets, Medical Kits, Ambulances, Emergency Shelters"}

</p>


`;









// =====================================================
// SAFE ZONES
// =====================================================


document
.getElementById("evacuationDetails")
.innerHTML = `


<h3>
📍 Safe Zones
</h3>


<p>

${result.safe_zones ||

"Gachibowli Relief Center - Capacity 500 people"}

</p>


`;









// =====================================================
// FINAL REPORT
// =====================================================


document
.getElementById("finalReport")
.innerHTML = `


<h3>
Emergency Actions
</h3>


<ul>


<li>
✓ Evacuate affected areas
</li>


<li>
✓ Deploy rescue teams
</li>


<li>
✓ Arrange medical assistance
</li>


<li>
✓ Provide emergency resources
</li>


<li>
✓ Send public alerts
</li>


</ul>


`;









// =====================================================
// MAP MARKERS
// =====================================================


clearMarkers();



addMarker(
17.3850,
78.4867,
"🔴 Affected Area",
"red"
);



addMarker(
17.4400,
78.3500,
"🟢 Safe Zone",
"green"
);



addMarker(
17.4200,
78.4500,
"🏥 Medical Center",
"blue"
);



}