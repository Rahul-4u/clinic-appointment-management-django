/**
 * Doccure — Aurora Neo-Clinical Interactive Engine
 */
document.addEventListener("DOMContentLoaded", () => {
  const htmlEl = document.documentElement;

  /* 1. Theme Switcher (Dark / Light) */
  const themeBtn = document.getElementById("docThemeToggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const current = htmlEl.getAttribute("data-theme") || "dark";
      const next = current === "dark" ? "light" : "dark";
      htmlEl.setAttribute("data-theme", next);
      localStorage.setItem("doccure_theme", next);
    });
  }

  /* 2. Scroll Progress Bar, Sticky Navbar & Back-to-Top */
  const progressBar = document.getElementById("docScrollProgress");
  const navbar = document.getElementById("docNavbarMain");
  const backTopBtn = document.getElementById("docBackTop");

  const handleScroll = () => {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const docHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;

    if (progressBar && docHeight > 0) {
      progressBar.style.width = `${Math.min(100, (scrollTop / docHeight) * 100)}%`;
    }
    if (navbar) {
      navbar.classList.toggle("is-scrolled", scrollTop > 24);
    }
    if (backTopBtn) {
      backTopBtn.classList.toggle("is-visible", scrollTop > 360);
    }
  };

  window.addEventListener("scroll", handleScroll, { passive: true });
  handleScroll();

  if (backTopBtn) {
    backTopBtn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* 3. Scroll Reveal Animations */
  const revealEls = document.querySelectorAll(".doc-reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    const revealObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            revealObs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    revealEls.forEach((el) => revealObs.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }

  /* 4. Animated Stat Counters */
  const counters = document.querySelectorAll(".doc-count-up");
  if ("IntersectionObserver" in window && counters.length) {
    const countObs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          const el = entry.target;
          const target = parseInt(el.dataset.target || "0", 10);
          const suffix = el.dataset.suffix || "";
          const duration = 1200;
          const start = performance.now();

          const tick = (now) => {
            const p = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - p, 3);
            el.textContent = `${Math.floor(eased * target).toLocaleString()}${suffix}`;
            if (p < 1) {
              requestAnimationFrame(tick);
            } else {
              el.textContent = `${target.toLocaleString()}${suffix}`;
            }
          };

          requestAnimationFrame(tick);
          countObs.unobserve(el);
        });
      },
      { threshold: 0.4 }
    );
    counters.forEach((el) => countObs.observe(el));
  }

  /* 5. Cursor Spotlight Glow on Cards */
  document.querySelectorAll(".doc-spotlight").forEach((card) => {
    card.addEventListener("mousemove", (e) => {
      const rect = card.getBoundingClientRect();
      card.style.setProperty("--mouse-x", `${e.clientX - rect.left}px`);
      card.style.setProperty("--mouse-y", `${e.clientY - rect.top}px`);
    });
  });

  /* 6. Subtle 3D Parallax Tilt on Hero Visual */
  const heroStage = document.querySelector(".doc-hero-stage");
  const heroCard = document.querySelector(".doc-hero-photo-wrap");
  if (heroStage && heroCard && window.matchMedia("(pointer: fine)").matches) {
    heroStage.addEventListener("mousemove", (e) => {
      const rect = heroStage.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width - 0.5;
      const y = (e.clientY - rect.top) / rect.height - 0.5;
      heroCard.style.transform = `rotateY(${x * 6}deg) rotateX(${-y * 6}deg)`;
    });
    heroStage.addEventListener("mouseleave", () => {
      heroCard.style.transform = "rotateY(0deg) rotateX(0deg)";
    });
  }

  /* 7. Interactive Homepage Doctor Specialty Filter */
  const filterBtns = document.querySelectorAll("#homeDoctorFilters .doc-filter-pill");
  const doctorCols = document.querySelectorAll("#homeDoctorGrid .doc-doctor-col");
  if (filterBtns.length && doctorCols.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        filterBtns.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const selected = btn.dataset.specialty || "all";

        doctorCols.forEach((col) => {
          const match = selected === "all" || col.dataset.specialty === selected;
          if (match) {
            col.style.display = "";
            requestAnimationFrame(() => {
              col.style.opacity = "1";
              col.style.transform = "scale(1)";
            });
          } else {
            col.style.display = "none";
          }
        });
      });
    });
  }
});
