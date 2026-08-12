const container = document.getElementById("container");
const btn = document.getElementById("toggleBtn");

btn.addEventListener("click", () => {
    container.classList.toggle("active");
});