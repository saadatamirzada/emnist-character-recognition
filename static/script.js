(function () {
    // These variables are now protected inside this scope
    const canvas = document.getElementById('drawingCanvas');
    const ctx = canvas.getContext('2d');
    let isDrawing = false;

    // Setup Canvas context
    ctx.lineWidth = 15; // Thick lines for better recognition
    ctx.lineCap = 'round';
    ctx.strokeStyle = 'black';

    // Mouse Event Listeners
    canvas.addEventListener('mousedown', startDrawing);
    canvas.addEventListener('mouseup', stopDrawing);
    canvas.addEventListener('mousemove', draw);

    // Touch Support (for mobile)
    canvas.addEventListener('touchstart', (e) => {
        if (e.touches.length === 1) startDrawing(e.touches[0]);
    });
    canvas.addEventListener('touchend', stopDrawing);
    canvas.addEventListener('touchmove', (e) => {
        e.preventDefault();
        if (e.touches.length === 1) draw(e.touches[0]);
    }, { passive: false });

    function startDrawing(e) {
        isDrawing = true;
        ctx.beginPath();
        const rect = canvas.getBoundingClientRect();
        ctx.moveTo(e.clientX - rect.left, e.clientY - rect.top);
    }

    function stopDrawing() {
        isDrawing = false;
        ctx.closePath();
    }

    function draw(e) {
        if (!isDrawing) return;

        const rect = canvas.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        ctx.lineTo(x, y);
        ctx.stroke();
        // Removed redundant beginPath/moveTo for smoother lines
    }

    function clearCanvas() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        const resultsDiv = document.getElementById('results');
        if (resultsDiv) resultsDiv.innerHTML = '';
    }

    async function predict() {
        const imageBase64 = canvas.toDataURL('image/png');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ image: imageBase64 })
            });

            if (!response.ok) throw new Error('Prediction request failed');

            const data = await response.json();
            displayResults(data);
        } catch (error) {
            console.error("Error:", error);
        }
    }

    function displayResults(data) {
        const resultsDiv = document.getElementById('results');
        resultsDiv.innerHTML = '<h3>Top Predictions:</h3>';

        data.forEach(item => {
            const percentage = item.probability.toFixed(2);
            const html = `
                <div class="result-item">
                    <span><strong>${item.char}</strong> (${percentage}%)</span>
                    <div class="bar-container">
                        <div class="bar" style="width: ${percentage}%"></div>
                    </div>
                </div>
            `;
            resultsDiv.innerHTML += html;
        });
    }

    // EXPOSE FUNCTIONS TO HTML BUTTONS
    window.predict = predict;
    window.clearCanvas = clearCanvas;

})();