const fruitList = document.getElementById('fruit-list');

fruitList.innerHTML = '<div class="loading">Loading fruits...</div>';

fetch('http://127.0.0.1:8000/fruits/')
    .then(response => response.json())
    .then(data => {
        console.log('Data from backend:', data);
        
        fruitList.innerHTML = '';
        
        data.forEach(fruit => {
            const li = document.createElement('li');
            li.innerHTML = `
                <div class="fruit-name">${fruit.name}</div>
                <div class="fruit-details">
                    <span>${fruit.weight}g</span>
                    <span>${fruit.color}</span>
                </div>
            `;
            fruitList.appendChild(li);
        });
    })
    .catch(error => {
        console.error('Error loading data:', error);
        fruitList.innerHTML = '<div class="loading">❌ Error loading data</div>';
    });