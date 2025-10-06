document.addEventListener('DOMContentLoaded', function() {
    var plot = document.getElementById('plot');
    plot.on('plotly_click', function(data){
        var point = {
            x: data.points[0].x,
            y: data.points[0].y
        };
        fetch('/click', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(point)
        })
        .then(response => response.json())
        .then(result => console.log(result));
    });
});