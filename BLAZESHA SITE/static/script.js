window.addEventListener("scroll", function () {

    const scrollTop = window.scrollY;

    const maxScroll = document.documentElement.scrollHeight - window.innerHeight;

    const progress = maxScroll > 0 ? scrollTop / maxScroll : 0;

    const red = Math.round(8 + progress * 100);
    const green = Math.round(13 - progress * 8);
    const blue = Math.round(24 - progress * 8);

    document.body.style.backgroundColor =
        `rgb(${red}, ${green}, ${blue})`;

});