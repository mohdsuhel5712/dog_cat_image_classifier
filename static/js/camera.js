const video =
document.getElementById("video");

navigator.mediaDevices
.getUserMedia({
video:true
})
.then(stream=>{
video.srcObject = stream;
});

document
.getElementById("capture")
.addEventListener(
"click",
()=>{

const canvas =
document.getElementById(
"canvas"
);

const ctx =
canvas.getContext("2d");

ctx.drawImage(
video,
0,
0,
400,
300
);

const imageData =
canvas.toDataURL(
"image/png"
);

document
.getElementById(
"captured_image"
).value = imageData;

});