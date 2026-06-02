let cart = [];

function addToCart(name, price, button) {
    cart.push({ name, price });
    renderCart();

    animateToCart(button);
}

function removeFromCart(index) {
    cart.splice(index, 1);
    renderCart();
}

function renderCart() {
    const cartList = document.getElementById("cart-items");
    const totalEl = document.getElementById("total");

    cartList.innerHTML = "";

    let total = 0;

    cart.forEach((item, index) => {
        total += item.price;

        const li = document.createElement("li");
        li.innerHTML = `
            ${item.name} - ${item.price} тг
            <button onclick="removeFromCart(${index})">Удалить</button>
        `;
        cartList.appendChild(li);
    });

    totalEl.textContent = total;
}

/* АНИМАЦИЯ ЛЕТЯЩЕЙ КАРТИНКИ */
function animateToCart(button) {
    const card = button.parentElement;
    const img = card.querySelector("img");

    const flyingImg = img.cloneNode(true);
    flyingImg.classList.add("flying");

    document.body.appendChild(flyingImg);

    const rect = img.getBoundingClientRect();

    flyingImg.style.left = rect.left + "px";
    flyingImg.style.top = rect.top + "px";

    const cart = document.querySelector(".cart");
    const cartRect = cart.getBoundingClientRect();

    setTimeout(() => {
        flyingImg.style.left = cartRect.left + "px";
        flyingImg.style.top = cartRect.top + "px";
        flyingImg.style.width = "20px";
        flyingImg.style.height = "20px";
        flyingImg.style.opacity = "0";
    }, 10);

    setTimeout(() => {
        flyingImg.remove();
    }, 900);
}