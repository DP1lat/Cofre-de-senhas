const copyBtn = document.getElementById('copiar');
const clearBtn = document.getElementById('limpar');
const password = document.getElementById('campo-senha');
const result = document.querySelector('.resultado')

if (copyBtn && clearBtn && password && result) {
    copyBtn.addEventListener('click', () => {
        password.select();
        password.setSelectionRange(0, 99999);
        navigator.clipboard.writeText(password.value);
        alert('Senha Copiada');
    });

    clearBtn.addEventListener('click', () => {
        password.value = '';
        result.style.display = 'none';
    });

    if (password.value.length > 0) {
        const largura = Math.min(password.value.length + 2, 80);
        password.style.width = largura + "ch";
    }
}
