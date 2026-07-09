const yo = document.querySelector(".rock")
const nvdiv = document.querySelector(".nvdiv")

const toggleNavbar = () => {
nvdiv.classList.toggle("active");
}

yo.addEventListener('click', () => toggleNavbar() );
