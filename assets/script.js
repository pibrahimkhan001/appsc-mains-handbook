/* ==========================================================
   APPSC Group-I Mains Prep Handbook — Client-Side Scripts
   Theme switcher, mobile drawer, sidebar subcategories, filter tabs & search
   ========================================================== */

(function () {
  "use strict";

  const THEME_KEY = "appsc-mains-theme";
  const root = document.documentElement;

  // ---------- 1. Theme Management ----------
  function getSavedTheme() {
    try {
      return localStorage.getItem(THEME_KEY);
    } catch (_e) {
      return null;
    }
  }

  function saveTheme(theme) {
    try {
      localStorage.setItem(THEME_KEY, theme);
    } catch (_e) {}
  }

  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    const isDark = theme === "dark";
    document.querySelectorAll(".theme-toggle").forEach(function (btn) {
      btn.innerHTML = isDark
        ? '<span class="theme-icon">☀</span> <span class="theme-label">Light</span>'
        : '<span class="theme-icon">☾</span> <span class="theme-label">Dark</span>';
      btn.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
    });
  }

  function initTheme() {
    const saved = getSavedTheme();
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const initial = saved || (prefersDark ? "dark" : "light");
    applyTheme(initial);

    document.querySelectorAll(".theme-toggle").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const current = root.getAttribute("data-theme") || "light";
        const next = current === "dark" ? "light" : "dark";
        applyTheme(next);
        saveTheme(next);
      });
    });
  }

  const COLLAPSE_KEY = "appsc-sidebar-collapsed";

  // ---------- 2. Desktop Sidebar Collapse & Mobile Drawer ----------
  function initSidebar() {
    const layout = document.getElementById("siteLayout") || document.querySelector(".layout");
    const sidebar = document.getElementById("siteSidebar") || document.querySelector(".sidebar");
    const menuToggle = document.getElementById("menuToggle") || document.querySelector(".menu-toggle");
    const desktopToggle = document.getElementById("sidebarDesktopToggle") || document.querySelector(".sidebar-desktop-toggle");
    const closeBtn = document.getElementById("sidebarCloseBtn") || document.querySelector(".sidebar-close-btn");

    if (!sidebar) return;

    // Mobile Backdrop
    let backdrop = document.querySelector(".sidebar-backdrop");
    if (!backdrop) {
      backdrop = document.createElement("div");
      backdrop.className = "sidebar-backdrop";
      document.body.appendChild(backdrop);
    }

    function openMobileDrawer() {
      sidebar.classList.add("open");
      backdrop.classList.add("open");
      document.body.style.overflow = "hidden";
      if (menuToggle) menuToggle.setAttribute("aria-expanded", "true");
    }

    function closeMobileDrawer() {
      sidebar.classList.remove("open");
      backdrop.classList.remove("open");
      document.body.style.overflow = "";
      if (menuToggle) menuToggle.setAttribute("aria-expanded", "false");
    }

    if (menuToggle) {
      menuToggle.addEventListener("click", function () {
        if (sidebar.classList.contains("open")) closeMobileDrawer();
        else openMobileDrawer();
      });
    }

    if (closeBtn) {
      closeBtn.addEventListener("click", closeMobileDrawer);
    }

    backdrop.addEventListener("click", closeMobileDrawer);

    // Desktop Collapse Toggle
    function setDesktopCollapsed(collapsed) {
      if (!layout) return;
      if (collapsed) {
        layout.classList.add("sidebar-collapsed");
        if (desktopToggle) {
          desktopToggle.classList.add("is-collapsed");
          desktopToggle.setAttribute("aria-expanded", "false");
          desktopToggle.title = "Expand Menu (Alt+S)";
        }
      } else {
        layout.classList.remove("sidebar-collapsed");
        if (desktopToggle) {
          desktopToggle.classList.remove("is-collapsed");
          desktopToggle.setAttribute("aria-expanded", "true");
          desktopToggle.title = "Collapse Menu (Alt+S)";
        }
      }
      try {
        localStorage.setItem(COLLAPSE_KEY, collapsed ? "true" : "false");
      } catch (_e) {}
    }

    if (desktopToggle) {
      desktopToggle.addEventListener("click", function () {
        const isCollapsed = layout ? layout.classList.contains("sidebar-collapsed") : false;
        setDesktopCollapsed(!isCollapsed);
      });
    }

    // Restore desktop collapsed state on wide screens
    if (window.innerWidth > 1024) {
      try {
        const savedCollapsed = localStorage.getItem(COLLAPSE_KEY);
        if (savedCollapsed === "true") {
          setDesktopCollapsed(true);
        }
      } catch (_e) {}
    }

    // Keyboard shortcut (Alt+S) to toggle menu
    document.addEventListener("keydown", function (e) {
      if ((e.altKey && e.key.toLowerCase() === "s") || (e.ctrlKey && e.key.toLowerCase() === "b")) {
        e.preventDefault();
        if (window.innerWidth > 1024) {
          const isCollapsed = layout ? layout.classList.contains("sidebar-collapsed") : false;
          setDesktopCollapsed(!isCollapsed);
        } else {
          if (sidebar.classList.contains("open")) closeMobileDrawer();
          else openMobileDrawer();
        }
      }
      if (e.key === "Escape" && sidebar.classList.contains("open")) {
        closeMobileDrawer();
      }
    });

    // Close mobile drawer when a link is clicked
    sidebar.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        if (window.innerWidth <= 1024) closeMobileDrawer();
      });
    });
  }

  // ---------- 3. Sidebar Subcategories Accordion ----------
  function initSidebarAccordion() {
    const toggleButtons = document.querySelectorAll(".nav-toggle-btn");
    toggleButtons.forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        e.stopPropagation();
        const navItem = btn.closest(".nav-item");
        if (!navItem) return;
        const sublist = navItem.querySelector(".nav-sublist");
        if (!sublist) return;

        const isCurrentlyOpen = sublist.classList.contains("is-open");
        if (isCurrentlyOpen) {
          sublist.classList.remove("is-open");
          btn.setAttribute("aria-expanded", "false");
          const icon = btn.querySelector(".toggle-icon");
          if (icon) icon.textContent = "▸";
        } else {
          sublist.classList.add("is-open");
          btn.setAttribute("aria-expanded", "true");
          const icon = btn.querySelector(".toggle-icon");
          if (icon) icon.textContent = "▾";
        }
      });
    });
  }

  // ---------- 4. Interactive Category Tabs, Sidebar Sync & Search Filter ----------
  function initCategoryAndSearch() {
    const pills = document.querySelectorAll(".cat-pill");
    const searchInput = document.getElementById("questionSearch");
    const questionCards = document.querySelectorAll(".qa, .personality-card");
    const tocGroups = document.querySelectorAll(".toc-group");
    const tocItems = document.querySelectorAll(".toc__list li");
    const sidebarSublinks = document.querySelectorAll(".sidebar .nav-sublink[data-cat]");

    let currentCategory = "all";
    let currentSearchTerm = "";

    function applyFilters() {
      // 1. Filter Question / Personality Cards
      questionCards.forEach(function (card) {
        const cardCat = card.getAttribute("data-category") || "";
        const cardText = card.textContent.toLowerCase();

        const matchesCat = currentCategory === "all" || cardCat.toLowerCase() === currentCategory.toLowerCase();
        const matchesSearch = !currentSearchTerm || cardText.includes(currentSearchTerm);

        if (matchesCat && matchesSearch) {
          card.style.display = "";
        } else {
          card.style.display = "none";
        }
      });

      // 2. Filter TOC Groups and individual TOC Items
      if (tocGroups.length > 0) {
        tocGroups.forEach(function (group) {
          const groupCat = group.getAttribute("data-category") || "";
          const matchesCat = currentCategory === "all" || groupCat.toLowerCase() === currentCategory.toLowerCase();

          if (!matchesCat) {
            group.style.display = "none";
            return;
          }

          let visibleItemsInGroup = 0;
          group.querySelectorAll("li").forEach(function (li) {
            const itemText = li.textContent.toLowerCase();
            const matchesSearch = !currentSearchTerm || itemText.includes(currentSearchTerm);
            if (matchesSearch) {
              li.style.display = "";
              visibleItemsInGroup++;
            } else {
              li.style.display = "none";
            }
          });

          group.style.display = visibleItemsInGroup > 0 ? "" : "none";
        });
      } else if (tocItems.length > 0) {
        tocItems.forEach(function (li) {
          const itemCat = li.getAttribute("data-category") || "";
          const itemText = li.textContent.toLowerCase();

          const matchesCat = currentCategory === "all" || itemCat.toLowerCase() === currentCategory.toLowerCase();
          const matchesSearch = !currentSearchTerm || itemText.includes(currentSearchTerm);

          li.style.display = matchesCat && matchesSearch ? "" : "none";
        });
      }
    }

    function syncActiveSublinks(catName) {
      sidebarSublinks.forEach(function (link) {
        const linkCat = link.getAttribute("data-cat") || "";
        if (catName !== "all" && linkCat.toLowerCase() === catName.toLowerCase()) {
          link.classList.add("active-sub");
        } else {
          link.classList.remove("active-sub");
        }
      });
    }

    function selectCategory(catName, shouldScroll) {
      currentCategory = catName || "all";

      // Update TOC filter pills
      pills.forEach(function (p) {
        const pillCat = p.getAttribute("data-cat") || "all";
        if (pillCat.toLowerCase() === currentCategory.toLowerCase()) {
          p.classList.add("is-active");
        } else {
          p.classList.remove("is-active");
        }
      });

      // Update sidebar sublinks
      syncActiveSublinks(currentCategory);

      // Apply visibility filters
      applyFilters();

      // Update URL query string without reloading
      if (window.history && window.history.replaceState) {
        const url = new URL(window.location.href);
        if (currentCategory && currentCategory !== "all") {
          url.searchParams.set("cat", currentCategory);
        } else {
          url.searchParams.delete("cat");
        }
        window.history.replaceState(null, "", url.toString());
      }

      if (shouldScroll) {
        const target = document.getElementById("categoryFilterBar") || document.getElementById("toc") || document.getElementById("main");
        if (target) {
          target.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }
    }

    // Category pill click handler
    pills.forEach(function (pill) {
      pill.addEventListener("click", function () {
        const cat = pill.getAttribute("data-cat") || "all";
        selectCategory(cat, false);
      });
    });

    // Sidebar sublink click handler for on-page category selection
    sidebarSublinks.forEach(function (sublink) {
      sublink.addEventListener("click", function (e) {
        const href = sublink.getAttribute("href") || "";
        const hrefPath = href.split("?")[0].split("/").pop();
        const currentPath = window.location.pathname.split("/").pop() || "index.html";

        // If sublink points to current page, intercept and filter in place
        if (hrefPath === currentPath) {
          e.preventDefault();
          const targetCat = sublink.getAttribute("data-cat");
          selectCategory(targetCat, true);

          // Close mobile drawer if open
          const sidebar = document.querySelector(".sidebar");
          const backdrop = document.querySelector(".sidebar-backdrop");
          if (sidebar && sidebar.classList.contains("open")) {
            sidebar.classList.remove("open");
            if (backdrop) backdrop.classList.remove("open");
            document.body.style.overflow = "";
          }
        }
      });
    });

    // Search input handler
    if (searchInput) {
      searchInput.addEventListener("input", function (e) {
        currentSearchTerm = e.target.value.toLowerCase().trim();
        applyFilters();
      });
    }

    // 5. Initial URL Query Param Parsing (?cat=...)
    try {
      const params = new URLSearchParams(window.location.search);
      const urlCat = params.get("cat");
      if (urlCat) {
        selectCategory(urlCat, false);
      }
    } catch (_e) {}
  }

  // ---------- 5. Active Nav Highlighting ----------
  function initActiveNav() {
    const path = window.location.pathname;
    const currentFile = path.split("/").pop() || "index.html";

    document.querySelectorAll(".sidebar .nav-link").forEach(function (a) {
      const href = a.getAttribute("href") || "";
      const hrefFile = href.split("?")[0].split("#")[0].split("/").pop();
      if (hrefFile === currentFile && currentFile !== "") {
        a.classList.add("active");
        const navItem = a.closest(".nav-item");
        if (navItem) {
          navItem.classList.add("is-active");
          const sublist = navItem.querySelector(".nav-sublist");
          if (sublist) sublist.classList.add("is-open");
          const toggleBtn = navItem.querySelector(".nav-toggle-btn");
          if (toggleBtn) {
            toggleBtn.setAttribute("aria-expanded", "true");
            const icon = toggleBtn.querySelector(".toggle-icon");
            if (icon) icon.textContent = "▾";
          }
        }
      }
    });
  }

  // ---------- Initialize on DOM Ready ----------
  function init() {
    initTheme();
    initSidebar();
    initSidebarAccordion();
    initActiveNav();
    initCategoryAndSearch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

