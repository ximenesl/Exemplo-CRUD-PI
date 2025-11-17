// Tenta pegar o token salvo no navegador. Se não tiver, começa vazio.
let TOKEN = localStorage.getItem("token_pi") || "";

// Mude a porta conforme necessário (3000 ou 5000)
const API = "http://localhost:3000"; 
// const API = "https://SEU-LINK-DO-CODESPACE.app.github.dev";

// Se já tiver token ao abrir a página, tenta carregar a lista direto
if (TOKEN) {
    console.log("Token encontrado, carregando dados...");
    carregar();
    // Opcional: Esconder tela de login e mostrar a de itens
}

async function register() {
    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;
    
    const r = await fetch(API + "/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, senha })
    });

    if (r.ok) alert("Registrado com sucesso! Faça login.");
    else alert("Erro ao registrar. Tente outro email.");
}

async function login() {
    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;
    
    const r = await fetch(API + "/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, senha })
    });

    const data = await r.json();
    
    if (data.token) {
        TOKEN = data.token;
        // AQUI ESTÁ A MÁGICA: Salva no navegador
        localStorage.setItem("token_pi", TOKEN);
        
        alert("Logado com sucesso!");
        carregar();
    } else {
        alert(data.error || "Erro no login");
    }
}

function logout() {
    TOKEN = "";
    localStorage.removeItem("token_pi"); // Remove do navegador
    document.getElementById("lista").innerHTML = ""; // Limpa a tela
    alert("Você saiu do sistema.");
}

async function carregar() {
    if (!TOKEN) return; // Se não tem token, não faz nada

    const r = await fetch(API + "/items", { headers: { Authorization: TOKEN } });
    
    if (r.status === 401 || r.status === 403) {
        // Se o token venceu ou é inválido, força o logout
        alert("Sessão expirada. Faça login novamente.");
        logout();
        return;
    }

    const data = await r.json();
    const lista = document.getElementById("lista");
    lista.innerHTML = "";

    data.forEach(item => {
        const li = document.createElement("li");
        li.innerHTML = `
            <span>${item.name}</span>
            <button onclick="editarItem(${item.id})">Editar</button>
            <button onclick="deletarItem(${item.id})">Excluir</button>
        `;
        lista.appendChild(li);
    });
}

async function addItem() {
    const name = document.getElementById("item").value;
    if (!name) return alert("Digite um nome!");

    await fetch(API + "/items", {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: TOKEN },
        body: JSON.stringify({ name })
    });
    
    document.getElementById("item").value = "";
    carregar();
}

async function deletarItem(id) {
    if (!confirm("Tem certeza que deseja excluir?")) return;
    
    await fetch(API + "/items/" + id, {
        method: "DELETE",
        headers: { Authorization: TOKEN }
    });
    carregar();
}

async function editarItem(id) {
    const novoNome = prompt("Novo nome do item:");
    if (!novoNome) return;

    await fetch(API + "/items/" + id, {
        method: "PUT",
        headers: { "Content-Type": "application/json", Authorization: TOKEN },
        body: JSON.stringify({ name: novoNome })
    });
    carregar();
}