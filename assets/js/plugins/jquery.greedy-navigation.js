/*
GreedyNav.js - https://github.com/lukejacksonn/GreedyNav
Licensed under the MIT license - http://opensource.org/licenses/MIT
Copyright (c) 2015 Luke Jackson http://lukejacksonn.com
Extended with accessible nested dropdowns (desktop hover/click + narrow disclosure).
*/

$(function() {

  var $btn = $("nav.greedy-nav .greedy-nav__toggle");
  var $vlinks = $("nav.greedy-nav .visible-links");
  var $hlinks = $("nav.greedy-nav .hidden-links");
  var $nav = $("nav.greedy-nav");
  var $logo = $("nav.greedy-nav .site-logo");
  var $logoImg = $("nav.greedy-nav .site-logo img");
  var $title = $("nav.greedy-nav .site-title");
  var $search = $("nav.greedy-nav button.search__toggle");
  var $extras = $("nav.greedy-nav .lang-sw, nav.greedy-nav .lh-find, nav.greedy-nav .masthead__theme-toggle"); // language switcher, find & theme toggle

  if (!$nav.length) return;

  var numOfItems, totalSpace, closingTime, breakWidths;

  function closeDropdown(li) {
    if (!li) return;
    li.classList.remove("is-open", "is-flip-right");
    delete li.dataset.hoverPreview;
    var toggle = li.querySelector(".masthead__sub-toggle");
    if (toggle) toggle.setAttribute("aria-expanded", "false");
  }

  function closeAllDropdowns(exceptLi) {
    var items = $nav[0].querySelectorAll("[data-nav-dropdown].is-open");
    for (var i = 0; i < items.length; i++) {
      if (items[i] !== exceptLi) closeDropdown(items[i]);
    }
  }

  function positionWideSubmenu(li) {
    if (!li || !li.parentElement || !li.parentElement.classList.contains("visible-links")) return;
    var sub = li.querySelector(".masthead__submenu");
    if (!sub) return;
    li.classList.remove("is-flip-right");
    var rect = sub.getBoundingClientRect();
    if (rect.right > window.innerWidth - 12) {
      li.classList.add("is-flip-right");
    }
  }

  function openDropdown(li, isPreview) {
    if (!li) return;
    var inVisible = li.parentElement && li.parentElement.classList.contains("visible-links");
    if (inVisible) closeAllDropdowns(li);
    li.classList.add("is-open");
    if (isPreview) li.dataset.hoverPreview = "true";
    else delete li.dataset.hoverPreview;
    var toggle = li.querySelector(".masthead__sub-toggle");
    if (toggle) toggle.setAttribute("aria-expanded", "true");
    if (inVisible) positionWideSubmenu(li);
  }

  function measureLinks() {
    numOfItems = 0;
    totalSpace = 0;
    closingTime = 1000;
    breakWidths = [];

    function addWidth(i, w) {
      totalSpace += w;
      numOfItems += 1;
      breakWidths.push(totalSpace);
    }

    function hiddenWidth(obj) {
      var clone = obj.clone();
      clone.removeClass("is-open");
      clone.css("visibility", "hidden");
      $vlinks.append(clone);
      addWidth(0, clone.outerWidth());
      clone.remove();
    }

    $vlinks.children().outerWidth(addWidth);
    $hlinks.children().each(function() { hiddenWidth($(this)); });
  }

  measureLinks();

  var winWidth = $(window).width();
  var lastBreakpoint = winWidth < 768 ? 0 : winWidth < 1024 ? 1 : winWidth < 1280 ? 2 : 3;
  var availableSpace, numOfVisibleItems, requiredSpace, timer;

  function check() {
    winWidth = $(window).width();
    var curBreakpoint = winWidth < 768 ? 0 : winWidth < 1024 ? 1 : winWidth < 1280 ? 2 : 3;
    if (curBreakpoint !== lastBreakpoint) measureLinks();
    lastBreakpoint = curBreakpoint;

    numOfVisibleItems = $vlinks.children().length;
    availableSpace = $nav.innerWidth()
                   - ($logo.length !== 0 ? $logo.outerWidth(true) : 0)
                   - ($title.length !== 0 ? $title.outerWidth(true) : 0)
                   - ($search.length !== 0 ? $search.outerWidth(true) : 0)
                   - $extras.get().reduce(function(sum, el) { return sum + ($(el).is(":visible") ? $(el).outerWidth() + 12 : 0); }, 0) // not (true): an auto margin measures as the free space itself
                   - (numOfVisibleItems !== breakWidths.length ? $btn.outerWidth(true) : 0);
    // the two oldest period mastheads keep the links on a row of their own: the whole row is free
    if ($extras.length && winWidth >= 768 && $title.length && $vlinks[0].offsetTop >= $title[0].offsetTop + $title[0].offsetHeight) {
      availableSpace = $vlinks.width() - 8 * numOfItems;
    }
    requiredSpace = breakWidths[numOfVisibleItems - 1];

    if (requiredSpace > availableSpace && numOfVisibleItems > 0) {
      var $movedToHidden = $vlinks.children().last();
      closeDropdown($movedToHidden[0]);
      $movedToHidden.prependTo($hlinks);
      numOfVisibleItems -= 1;
      check();
    } else if (
      numOfVisibleItems < breakWidths.length &&
      availableSpace + (numOfVisibleItems === breakWidths.length - 1 ? $btn.outerWidth(true) : 0) > breakWidths[numOfVisibleItems]
    ) {
      var $movedToVisible = $hlinks.children().first();
      closeDropdown($movedToVisible[0]);
      $movedToVisible.appendTo($vlinks);
      numOfVisibleItems += 1;
      check();
    }

    $btn.attr("count", numOfItems - numOfVisibleItems);
    if (numOfVisibleItems === numOfItems) {
      $btn.addClass("hidden").removeClass("close").attr("aria-expanded", "false");
      $hlinks.addClass("hidden");
    } else {
      $btn.removeClass("hidden");
    }
  }

  $(window).on("resize", function() {
    check();
  });

  $btn.on("click", function() {
    var willOpen = $hlinks.hasClass("hidden");
    $hlinks.toggleClass("hidden", !willOpen);
    $(this).toggleClass("close", willOpen).attr("aria-expanded", willOpen ? "true" : "false");
    if (!willOpen) closeAllDropdowns();
    clearTimeout(timer);
  });

  $hlinks.on("mouseleave", function() {
    // Do not auto-collapse on pointerleave if a nested submenu inside hidden-links is open
    if ($hlinks[0].querySelector("[data-nav-dropdown].is-open")) return;
    timer = setTimeout(function() {
      $hlinks.addClass("hidden");
      $btn.removeClass("close").attr("aria-expanded", "false");
    }, closingTime);
  }).on("mouseenter", function() {
    clearTimeout(timer);
  });

  // Submenu disclosure & desktop hover preview
  var dropdownItems = Array.prototype.slice.call($nav[0].querySelectorAll("[data-nav-dropdown]"));
  dropdownItems.forEach(function(li) {
    var toggle = li.querySelector(".masthead__sub-toggle");
    var leaveTimer = null;

    if (toggle) {
      toggle.addEventListener("click", function(ev) {
        ev.stopPropagation();
        clearTimeout(leaveTimer);
        var isOpen = li.classList.contains("is-open");
        if (isOpen && li.dataset.hoverPreview === "true") {
          // Clicking while hover-previewing pins the submenu open
          delete li.dataset.hoverPreview;
          return;
        }
        if (isOpen) {
          closeDropdown(li);
        } else {
          openDropdown(li, false);
        }
      });
    }

    li.addEventListener("pointerenter", function(ev) {
      var inVisible = li.parentElement && li.parentElement.classList.contains("visible-links");
      if (!inVisible) return;
      if (ev.pointerType === "touch" || !window.matchMedia("(hover: hover)").matches) return;
      clearTimeout(leaveTimer);
      if (!li.classList.contains("is-open")) {
        openDropdown(li, true);
      }
    });

    li.addEventListener("pointerleave", function(ev) {
      var inVisible = li.parentElement && li.parentElement.classList.contains("visible-links");
      if (!inVisible || ev.pointerType === "touch") return;
      if (li.dataset.hoverPreview !== "true") return;
      clearTimeout(leaveTimer);
      leaveTimer = setTimeout(function() {
        if (li.dataset.hoverPreview === "true") closeDropdown(li);
      }, 150);
    });

    li.addEventListener("focusout", function(ev) {
      var inVisible = li.parentElement && li.parentElement.classList.contains("visible-links");
      if (!inVisible) return;
      if (ev.relatedTarget && !li.contains(ev.relatedTarget)) {
        closeDropdown(li);
      }
    });

    // Dismiss dropdown (and mobile drawer) when selecting a child destination, including same-page #hash tabs
    var subLinks = li.querySelectorAll(".masthead__submenu a");
    for (var j = 0; j < subLinks.length; j++) {
      subLinks[j].addEventListener("click", function() {
        closeDropdown(li);
        $hlinks.addClass("hidden");
        $btn.removeClass("close").attr("aria-expanded", "false");
      });
    }
  });

  // Dismiss open dropdowns & mobile drawer on outside click or Escape key
  document.addEventListener("click", function(ev) {
    if (!$nav[0].contains(ev.target)) {
      closeAllDropdowns();
      if (!$hlinks.hasClass("hidden")) {
        $hlinks.addClass("hidden");
        $btn.removeClass("close").attr("aria-expanded", "false");
      }
    }
  });

  document.addEventListener("keydown", function(ev) {
    if (ev.key !== "Escape") return;
    var openLi = $nav[0].querySelector("[data-nav-dropdown].is-open");
    if (openLi) {
      var hadFocus = openLi.contains(document.activeElement);
      var toggle = openLi.querySelector(".masthead__sub-toggle");
      closeDropdown(openLi);
      if (hadFocus && toggle) toggle.focus();
      return;
    }
    if (!$hlinks.hasClass("hidden")) {
      $hlinks.addClass("hidden");
      $btn.removeClass("close").attr("aria-expanded", "false").trigger("focus");
    }
  });

  if ($logoImg.length !== 0) {
    if (!($logoImg[0].complete || $logoImg[0].naturalWidth !== 0)) {
      $logoImg.one("load error", check);
    } else {
      check();
    }
  } else {
    check();
  }

});
