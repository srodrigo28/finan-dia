const form = document.querySelector("#login-form");
const emailInput = document.querySelector("#email");
const passwordInput = document.querySelector("#password");
const togglePasswordButton = document.querySelector("#toggle-password");

const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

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

  if (message) {
    input.parentElement.classList.add("is-invalid");
    error.textContent = message;
    error.classList.remove("hidden");
  } else {
    input.parentElement.classList.remove("is-invalid");
    error.textContent = "";
    error.classList.add("hidden");
  }
}

function validateForm() {
  const values = {
    email: emailInput.value.trim(),
    password: passwordInput.value.trim(),
  };

  let valid = true;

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
    setFieldError("password", "Informe sua senha.");
    valid = false;
  } else {
    setFieldError("password", "");
  }

  return valid;
}

async function submitLogin(event) {
  event.preventDefault();
  if (!validateForm()) {
    showToast("Revise os campos destacados.", "linear-gradient(135deg, #ef4444, #b91c1c)");
    return;
  }

  const submitButton = form.querySelector('button[type="submit"]');
  const originalButtonText = submitButton.innerHTML;
  submitButton.disabled = true;
  submitButton.innerHTML = "<span>Entrando...</span>";

  try {
    const response = await fetch("/api/auth/login", {
      method: "POST",
      credentials: "same-origin",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        email: emailInput.value.trim(),
        password: passwordInput.value.trim(),
        remember: document.querySelector("#remember").checked,
      }),
    });

    const result = await response.json();

    setFieldError("email", result.errors?.email || "");
    setFieldError("password", result.errors?.password || "");

    if (!response.ok) {
      showToast(result.message || "Nao foi possivel fazer login.", "linear-gradient(135deg, #ef4444, #b91c1c)");
      return;
    }

    showToast(result.message, "linear-gradient(135deg, #2563eb, #1d4ed8)");
    form.reset();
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

togglePasswordButton.addEventListener("click", () => {
  const isPassword = passwordInput.getAttribute("type") === "password";
  passwordInput.setAttribute("type", isPassword ? "text" : "password");
  togglePasswordButton.innerHTML = `<i data-lucide="${isPassword ? "eye-off" : "eye"}" class="h-6 w-6"></i>`;
  lucide.createIcons();
});

form.addEventListener("submit", submitLogin);
emailInput.addEventListener("input", () => setFieldError("email", ""));
passwordInput.addEventListener("input", () => setFieldError("password", ""));

lucide.createIcons();
