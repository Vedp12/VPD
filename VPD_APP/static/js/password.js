document.addEventListener("DOMContentLoaded", function () {
  const togglePassword = document.getElementById("togglePassword");
  const passwordInput = document.getElementById("password");

  if (togglePassword && passwordInput) {
    togglePassword.addEventListener("click", function () {
      const icon = this.querySelector("i");
      const isPassword = passwordInput.type === "password";

      passwordInput.type = isPassword ? "text" : "password";
      icon.classList.toggle("bi-eye-fill");
      icon.classList.toggle("bi-eye-slash-fill");
    });
  }

  // Copy password functionality for each row
  document.querySelectorAll(".copy-password-btn").forEach((button) => {
    button.addEventListener("click", function () {
      const password = this.parentElement.querySelector(".password-mask").getAttribute("data-password");
      navigator.clipboard.writeText(password).then(() => {
        // Optional: visual feedback
        const icon = this.querySelector("i");
        if (icon) {
          icon.classList.replace("bi-clipboard", "bi-clipboard-check");
          setTimeout(() => {
            icon.classList.replace("bi-clipboard-check", "bi-clipboard");
          }, 1200);
        }
      }).catch((err) => {
        console.error("Failed to copy: ", err);
      });
    });
  });
});