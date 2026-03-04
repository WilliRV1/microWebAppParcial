function getOrders() {
    fetch('http://192.168.80.3:5004/api/orders', {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json'
        },
        credentials: 'include'
    })
    .then(response => response.json())
    .then(data => {
        console.log(data);

        var orderListBody = document.querySelector('#order-list tbody');
        // Clear previous rows
        while (orderListBody.firstChild) {
            orderListBody.removeChild(orderListBody.firstChild);
        }

        data.forEach(order => {
            var row = document.createElement('tr');

            var idCell = document.createElement('td');
            idCell.textContent = order.id;
            row.appendChild(idCell);

            var usernameCell = document.createElement('td');
            usernameCell.textContent = order.username;
            row.appendChild(usernameCell);

            var emailCell = document.createElement('td');
            emailCell.textContent = order.email;
            row.appendChild(emailCell);

            var totalCell = document.createElement('td');
            totalCell.textContent = '$' + order.total.toFixed(2);
            row.appendChild(totalCell);

            var dateCell = document.createElement('td');
            dateCell.textContent = order.created_at;
            row.appendChild(dateCell);

            var productsCell = document.createElement('td');
            var productsList = order.products.map(function(p) { return p.name + ' (x' + p.quantity + ')'; }).join(', ');
            productsCell.textContent = productsList;
            row.appendChild(productsCell);

            orderListBody.appendChild(row);
        });
    })
    .catch(error => console.error('Error:', error));
}
