function search(){

let q=document.getElementById("search").value

fetch("http://localhost:5000/search?q="+q)
.then(res=>res.json())
.then(data=>{

let html=""

data.forEach(p=>{
html+=`<p>${p._source.name}</p>`
})

document.getElementById("results").innerHTML=html

})

}