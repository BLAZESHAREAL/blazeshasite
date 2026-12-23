window.addEventListener("scroll", function () {

    const scrollTop = window.scrollY;

    const pageHeight =
        document.documentElement.scrollHeight - window.innerHeight;

    const progress = pageHeight > 0
        ? scrollTop / pageHeight
        : 0;

    const redPosition = 100 - (progress * 100);

    document.body.style.backgroundPosition =
        `center ${redPosition}%`;

});