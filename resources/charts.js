$(function () {
    const defaults = Chart.defaults.global, $canvas = $('<canvas>').appendTo(document.body);
    defaults.defaultFontColor = $canvas.css('color');
    defaults.defaultFontFamily = $canvas.css('font-family');
    defaults.elements.arc.borderColor = $('#page-container').css('background-color');
    $canvas.remove();
});
