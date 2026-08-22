let slideIndex = 1;
showSlides(slideIndex);

// ⏱ Auto-change slides every 3 seconds (3000 ms)
setInterval(() => {
  plusSlides(1);
}, 3000);

function plusSlides(n) {
  showSlides(slideIndex += n);
}

function currentSlide(n) {
  showSlides(slideIndex = n);
}

function showSlides(n) {
  let i;
  let slides = document.getElementsByClassName("mySlides");
  let dots = document.getElementsByClassName("dot");
  if (n > slides.length) {slideIndex = 1}    
  if (n < 1) {slideIndex = slides.length}
  for (i = 0; i < slides.length; i++) {
    slides[i].style.display = "none";  
  }
  for (i = 0; i < dots.length; i++) {
    dots[i].className = dots[i].className.replace(" active", "");
  }
  slides[slideIndex - 1].style.display = "block";  
  dots[slideIndex - 1].className += " active";
}

function scrollContainer(direction) {
    const container = document.getElementById("productSlider");
    const scrollAmount = 470; // width + margin
    container.scrollBy({
      left: direction * scrollAmount,
      behavior: "smooth"
    });
  }

// this slide for

function scrollLeft() {
  document.getElementById("campaignScroll").scrollLeft -= 320;
}

function scrollRight() {
  document.getElementById("campaignScroll").scrollLeft += 320;
}

//  this code for footer2
document.querySelectorAll('.faq-item').forEach(item => {
    item.addEventListener('click', () => {
      item.classList.toggle('open');
    });
  });


// this code for popup form
function openForm() {
  document.getElementById("myForm").style.display = "block";
}

function closeForm() {
  document.getElementById("myForm").style.display = "none";
}

// admin login form
function openAdminForm() {
  document.getElementById("adminForm").style.display = "block";
}

function closeAdminForm() {
  document.getElementById("adminForm").style.display = "none";
}