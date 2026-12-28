const categorySearch = document.getElementById('categorySearch');

if (categorySearch) {
    categorySearch.addEventListener('input', function () {
        const searchValue = this.value.toLowerCase();
        const rows = document.querySelectorAll('#categoryTable tbody tr');

        rows.forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(searchValue) ? '' : 'none';
        });
    });
}


const productSearch = document.getElementById('productSearch');

if (productSearch) {
    productSearch.addEventListener('input', function () {
        const searchValue = this.value.toLowerCase();
        const rows = document.querySelectorAll('#productTable tbody tr');

        rows.forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(searchValue) ? '' : 'none';
        });
    });
}


const supplierSearch = document.getElementById('supplierSearch');

if (supplierSearch) {
    supplierSearch.addEventListener('input', function () {
        const searchValue = this.value.toLowerCase();
        const rows = document.querySelectorAll('#supplierTable tbody tr');

        rows.forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(searchValue) ? '' : 'none';
        });
    });
}



const purchaseSearch = document.getElementById('purchaseSearch');

if (purchaseSearch) {
    purchaseSearch.addEventListener('input', function () {
        const searchValue = this.value.toLowerCase();
        const rows = document.querySelectorAll('#purchaseTable tbody tr');

        rows.forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(searchValue) ? '' : 'none';
        });
    });
}


const saleSearch = document.getElementById('saleSearch');

if (saleSearch) {
    saleSearch.addEventListener('input', function () {
        const searchValue = this.value.toLowerCase();
        const rows = document.querySelectorAll('#saleTable tbody tr');

        rows.forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(searchValue) ? '' : 'none';
        });
    });
}
