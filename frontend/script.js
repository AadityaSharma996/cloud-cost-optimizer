async function loadData(){

let response = await fetch("http://localhost:5000/metrics");

let data = await response.json();

let table = document.querySelector("#instanceTable tbody");

let labels=[]
let values=[]

data.forEach(instance=>{

let row = `<tr>

<td>${instance.instance_id}</td>
<td>${instance.cpu_usage}%</td>
<td>${instance.status}</td>
<td>${instance.recommendation}</td>

</tr>`

table.innerHTML += row

labels.push(instance.instance_id)
values.push(instance.cpu_usage)

})

createChart(labels,values)

}

function createChart(labels,values){

new Chart(document.getElementById("cpuChart"),{

type:"bar",

data:{

labels:labels,

datasets:[{

label:"CPU Usage",

data:values

}]

}

})

}

loadData()
