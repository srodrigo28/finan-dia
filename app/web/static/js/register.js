const registerForm = document.querySelector("#register-form");
const registerPasswordInput = document.querySelector("#password");
const registerTogglePasswordButton = document.querySelector("#toggle-password");

const registerFields = ["name", "phone", "account_type", "email", "password", "terms"];
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const phonePattern = /^\(\d{2}\)\s\d{4,5}-\d{4}$/;
const passwordPattern = /^(?=.*[A-Za-z])(?=.*\d).{8,}$/;

function showToast(text, background) {
  Toastify({
    text,
    duration: 3500,
    gravity: "top",
    position: "right",
    stopOnFocus: true,
    style: {
      background,
      borderRadius: "16px",
      boxShadow: "0 18px 42px rgba(0,0,0,.35)",
      fontFamily: "Outfit, sans-serif",
    },
  }).showToast();
}

function redirectToApp(target) {
  window.location.replace(target || "/dashboard");
}

function setFieldError(fieldName, message) {
  const input = document.querySelector(`#${fieldName}`);
  const error = document.querySelector(`[data-error-for="${fieldName}"]`);
  const target = fieldName === "terms" ? input.closest("label")?.parentElement : input.parentElement;

  if (message) {
    if (target) {
      target.classList.add("is-invalid");
    }
    error.textContent = message;
    error.classList.remove("hidden");
  } else {
    if (target) {
      target.classList.remove("is-invalid");
    }
    error.textContent = "";
    error.classList.add("hidden");
  }
}

function applyPhoneMask(value) {
  const digits = value.replace(/\D/g, "").slice(0, 11);
  if (digits.length <= 2) {
    return digits ? `(${digits}` : "";
  }
  if (digits.length <= 6) {
    return `(${digits.slice(0, 2)}) ${digits.slice(2)}`;
  }
  if (digits.length <= 10) {
    return `(${digits.slice(0, 2)}) ${digits.slice(2, 6)}-${digits.slice(6)}`;
  }
  return `(${digits.slice(0, 2)}) ${digits.slice(2, 7)}-${digits.slice(7)}`;
}

function validateForm() {
  const values = {
    name: document.querySelector("#name").value.trim(),
    phone: document.querySelector("#phone").value.trim(),
    account_type: document.querySelector("#account_type").value.trim(),
    email: document.querySelector("#email").value.trim(),
    password: document.querySelector("#password").value.trim(),
    terms: document.querySelector("#terms").checked,
  };

  let valid = true;

  if (!values.name) {
    setFieldError("name", "Informe seu nome completo.");
    valid = false;
  } else if (values.name.split(/\s+/).length < 2) {
    setFieldError("name", "Informe nome e sobrenome.");
    valid = false;
  } else {
    setFieldError("name", "");
  }

  if (!values.phone) {
    setFieldError("phone", "Informe seu telefone.");
    valid = false;
  } else if (!phonePattern.test(values.phone)) {
    setFieldError("phone", "Use o formato (00) 00000-0000.");
    valid = false;
  } else {
    setFieldError("phone", "");
  }

  if (!values.account_type) {
    setFieldError("account_type", "Selecione o tipo de conta.");
    valid = false;
  } else {
    setFieldError("account_type", "");
  }

  if (!values.email) {
    setFieldError("email", "Informe seu e-mail.");
    valid = false;
  } else if (!emailPattern.test(values.email)) {
    setFieldError("email", "Informe um e-mail valido.");
    valid = false;
  } else {
    setFieldError("email", "");
  }

  if (!values.password) {
    setFieldError("password", "Crie uma senha.");
    valid = false;
  } else if (!passwordPattern.test(values.password)) {
    setFieldError("password", "Use ao menos 8 caracteres com letra e numero.");
    valid = false;
  } else {
    setFieldError("password", "");
  }

  if (!values.terms) {
    setFieldError("terms", "Voce precisa aceitar os Termos de Uso.");
    valid = false;
  } else {
    setFieldError("terms", "");
  }

  return valid;
}

async function submitRegister(event) {
  event.preventDefault();
  if (!validateForm()) {
    showToast("Revise os campos destacados.", "linear-gradient(135deg, #ef4444, #b91c1c)");
    return;
  }

  const submitButton = registerForm.querySelector('button[type="submit"]');
  const originalButtonText = submitButton.innerHTML;
  submitButton.disabled = true;
  submitButton.innerHTML = "<span>Criando conta...</span>";

  try {
    const response = await fetch("/api/auth/register", {
      method: "POST",
      credentials: "same-origin",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        name: document.querySelector("#name").value.trim(),
        phone: document.querySelector("#phone").value.trim(),
        account_type: document.querySelector("#account_type").value.trim(),
        email: document.querySelector("#email").value.trim(),
        password: document.querySelector("#password").value.trim(),
        terms: document.querySelector("#terms").checked,
      }),
    });

    const result = await response.json();

    registerFields.forEach((field) => setFieldError(field, result.errors?.[field] || ""));

    if (!response.ok) {
      showToast(result.message || "Nao foi possivel criar a conta.", "linear-gradient(135deg, #ef4444, #b91c1c)");
      return;
    }

    showToast(result.message, "linear-gradient(135deg, #2563eb, #1d4ed8)");
    registerForm.reset();
    setTimeout(() => {
      redirectToApp(result.redirect_to);
    }, 700);
  } catch (error) {
    showToast("Falha de comunicacao com a API.", "linear-gradient(135deg, #ef4444, #b91c1c)");
  } finally {
    submitButton.disabled = false;
    submitButton.innerHTML = originalButtonText;
    lucide.createIcons();
  }
}

registerTogglePasswordButton.addEventListener("click", () => {
  const isPassword = registerPasswordInput.getAttribute("type") === "password";
  registerPasswordInput.setAttribute("type", isPassword ? "text" : "password");
  registerTogglePasswordButton.innerHTML = `<i data-lucide="${isPassword ? "eye-off" : "eye"}" class="h-6 w-6"></i>`;
  lucide.createIcons();
});

document.querySelector("#phone").addEventListener("input", (event) => {
  event.target.value = applyPhoneMask(event.target.value);
  setFieldError("phone", "");
});

["name", "account_type", "email", "password"].forEach((field) => {
  document.querySelector(`#${field}`).addEventListener("input", () => setFieldError(field, ""));
});

document.querySelector("#terms").addEventListener("change", () => setFieldError("terms", ""));

registerForm.addEventListener("submit", submitRegister);

lucide.createIcons();
