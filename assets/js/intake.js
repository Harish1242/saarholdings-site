/* SAAR Holdings Ltd — 3-Step Intake Form Controller (Sell & Operational Management) */
(function () {
  var form = document.querySelector("form[data-intake-form]");
  if (!form) return;

  var formType = form.getAttribute("data-intake-form"); // "sell" | "management"
  var endpoint = form.getAttribute("action") || "https://os.saarholdings.co.uk/api/public/intake";
  var storageKey = "saar_intake_v1_" + formType;

  var MAX_FILES = 10;
  var MAX_FILE_BYTES = 25 * 1024 * 1024;
  var ALLOWED_EXT = [".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".csv"];

  var steps = Array.prototype.slice.call(form.querySelectorAll("[data-step]"));
  var progItems = Array.prototype.slice.call(document.querySelectorAll(".intake-progress li"));
  var currentStep = 1;
  var selectedFiles = [];

  var fileInput = form.querySelector('input[type="file"][name="files"]');
  var dropzone = form.querySelector("[data-dropzone]");
  var fileListEl = form.querySelector("[data-file-list]");
  var fileErrEl = form.querySelector("[data-file-error]");
  var bannerErrEl = form.querySelector("[data-form-error]");
  var submitBtn = form.querySelector('button[type="submit"]');
  var autosaveStatus = form.querySelector("[data-autosave-status]");

  function formatBytes(bytes) {
    if (bytes < 1024) return bytes + " B";
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(0) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  }

  function showStep(n, shouldScroll) {
    currentStep = n;
    steps.forEach(function (el) {
      var s = Number(el.getAttribute("data-step"));
      el.hidden = s !== n;
    });
    progItems.forEach(function (li, idx) {
      var s = idx + 1;
      li.classList.toggle("on", s === n);
      li.classList.toggle("done", s < n);
    });
    if (n === 4) {
      var prog = document.querySelector(".intake-progress");
      if (prog) prog.hidden = true;
    }
    var card = form.closest(".intake-card");
    if (shouldScroll && card && typeof card.scrollIntoView === "function") {
      var rect = card.getBoundingClientRect();
      if (rect.top < 0 || rect.top > window.innerHeight * 0.4) {
        card.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    }
  }

  function setFieldError(name, msg) {
    var box = form.querySelector('[data-f="' + name + '"]');
    if (!box) return;
    var err = box.querySelector(".err");
    box.classList.toggle("bad", Boolean(msg));
    if (err) err.textContent = msg || "";
  }

  function clearStepErrors(stepNum) {
    var stepEl = form.querySelector('[data-step="' + stepNum + '"]');
    if (!stepEl) return;
    stepEl.querySelectorAll("[data-f]").forEach(function (box) {
      box.classList.remove("bad");
      var err = box.querySelector(".err");
      if (err) err.textContent = "";
    });
    if (bannerErrEl) {
      bannerErrEl.hidden = true;
      bannerErrEl.textContent = "";
    }
  }

  function validateStep(stepNum) {
    clearStepErrors(stepNum);
    var firstBad = null;
    function fail(fieldName, msg, focusSelector) {
      setFieldError(fieldName, msg);
      if (!firstBad) {
        firstBad = form.querySelector(focusSelector || '[name="' + fieldName + '"]');
      }
    }

    if (stepNum === 1) {
      var name = (form.elements.name.value || "").trim();
      var phone = (form.elements.phone.value || "").trim();
      var email = (form.elements.email.value || "").trim();
      if (!name) fail("name", "Please enter your full name.");
      if (!phone || phone.replace(/\D+/g, "").length < 7) fail("phone", "Please enter a valid phone number.");
      if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) fail("email", "Please enter a valid email address.");
    } else if (stepNum === 2) {
      var biz = (form.elements.businessName.value || "").trim();
      var sec = (form.elements.sector.value || "").trim();
      var secOther = form.elements.sectorOther ? (form.elements.sectorOther.value || "").trim() : "";
      var loc = (form.elements.location.value || "").trim();
      if (!biz) fail("businessName", "Please enter your business name.");
      if (!sec) fail("sector", "Please select your business type or sector.");
      if (sec === "Other" && !secOther) fail("sectorOther", "Please specify your business type.");
      if (!loc) fail("location", "Please enter the town/city and postcode.");

      if (formType === "sell") {
        var tenureChecked = form.querySelector('input[name="tenure"]:checked');
        if (!tenureChecked) fail("tenure", "Please select Leasehold or Freehold.", 'input[name="tenure"]');
      } else {
        var timeline = (form.elements.timeline.value || "").trim();
        if (!timeline) fail("timeline", "Please choose your preferred timeline.");
      }
    } else if (stepNum === 3) {
      var consent = form.querySelector('input[name="consent"]');
      if (!consent || !consent.checked) {
        fail("consent", "Please confirm you agree to our Privacy Notice to continue.", 'input[name="consent"]');
      }
    }

    if (firstBad && typeof firstBad.focus === "function") {
      firstBad.focus();
      return false;
    }
    return true;
  }

  // Conditional UI toggles
  function syncConditionals() {
    var sec = form.elements.sector ? form.elements.sector.value : "";
    var secOtherWrap = form.querySelector("[data-cond-sector-other]");
    if (secOtherWrap) secOtherWrap.hidden = sec !== "Other";

    if (formType === "sell") {
      var tenureChecked = form.querySelector('input[name="tenure"]:checked');
      var isLeasehold = tenureChecked && tenureChecked.value === "Leasehold";
      var leaseWrap = form.querySelector("[data-cond-leasehold]");
      if (leaseWrap) leaseWrap.hidden = !isLeasehold;

      var notSure = form.querySelector('input[name="askingNotSure"]');
      var askingInput = form.elements.askingPrice;
      if (notSure && askingInput) {
        askingInput.disabled = notSure.checked;
        if (notSure.checked) askingInput.value = "";
      }
    }
  }

  // Silent localStorage autosave (text & choices only, never files)
  function saveDraft() {
    try {
      var data = {};
      Array.prototype.slice.call(form.elements).forEach(function (el) {
        if (!el.name || el.type === "file" || el.name === "_honey" || el.name === "consent") return;
        if (el.type === "radio") {
          if (el.checked) data[el.name] = el.value;
        } else if (el.type === "checkbox") {
          if (el.name === "supportWanted") {
            if (!Array.isArray(data[el.name])) data[el.name] = [];
            if (el.checked) data[el.name].push(el.value);
          } else {
            data[el.name] = el.checked;
          }
        } else {
          data[el.name] = el.value;
        }
      });
      localStorage.setItem(storageKey, JSON.stringify(data));
      if (autosaveStatus) autosaveStatus.textContent = "Progress saved on this device";
    } catch (_) {}
  }

  function restoreDraft() {
    try {
      var raw = localStorage.getItem(storageKey);
      if (!raw) return;
      var data = JSON.parse(raw);
      if (!data || typeof data !== "object") return;
      Array.prototype.slice.call(form.elements).forEach(function (el) {
        if (!el.name || !(el.name in data) || el.type === "file" || el.name === "_honey" || el.name === "consent") return;
        if (el.type === "radio") {
          el.checked = data[el.name] === el.value;
        } else if (el.type === "checkbox") {
          if (el.name === "supportWanted" && Array.isArray(data[el.name])) {
            el.checked = data[el.name].indexOf(el.value) !== -1;
          } else {
            el.checked = Boolean(data[el.name]);
          }
        } else if (typeof data[el.name] === "string") {
          el.value = data[el.name];
        }
      });
      if (autosaveStatus) autosaveStatus.textContent = "Saved progress restored";
    } catch (_) {}
  }

  // File handling
  function renderFiles() {
    if (!fileListEl) return;
    fileListEl.innerHTML = "";
    selectedFiles.forEach(function (file, idx) {
      var li = document.createElement("li");
      li.className = "file-item";
      var meta = document.createElement("div");
      meta.className = "file-meta";
      var nameSpan = document.createElement("span");
      nameSpan.className = "file-name";
      nameSpan.textContent = file.name;
      var sizeSpan = document.createElement("span");
      sizeSpan.className = "file-size";
      sizeSpan.textContent = formatBytes(file.size);
      meta.appendChild(nameSpan);
      meta.appendChild(sizeSpan);

      var rm = document.createElement("button");
      rm.type = "button";
      rm.className = "file-rm";
      rm.setAttribute("aria-label", "Remove " + file.name);
      rm.textContent = "×";
      rm.addEventListener("click", function () {
        selectedFiles.splice(idx, 1);
        renderFiles();
      });

      li.appendChild(meta);
      li.appendChild(rm);
      fileListEl.appendChild(li);
    });
  }

  function addFiles(list) {
    if (fileErrEl) fileErrEl.textContent = "";
    var errs = [];
    Array.prototype.slice.call(list || []).forEach(function (file) {
      if (selectedFiles.length >= MAX_FILES) {
        errs.push("Maximum " + MAX_FILES + " files per submission.");
        return;
      }
      var dot = file.name.lastIndexOf(".");
      var ext = dot >= 0 ? file.name.slice(dot).toLowerCase() : "";
      if (ALLOWED_EXT.indexOf(ext) === -1) {
        errs.push('"' + file.name + '" is not a supported file type (use JPG, PNG, WEBP, HEIC, PDF, Word, Excel, or CSV).');
        return;
      }
      if (file.size === 0) {
        errs.push('"' + file.name + '" is empty.');
        return;
      }
      if (file.size > MAX_FILE_BYTES) {
        errs.push('"' + file.name + '" exceeds the 25 MB per-file limit (' + formatBytes(file.size) + ').');
        return;
      }
      var dup = selectedFiles.some(function (f) { return f.name === file.name && f.size === file.size; });
      if (!dup) selectedFiles.push(file);
    });
    if (errs.length && fileErrEl) {
      fileErrEl.textContent = errs[0];
    }
    renderFiles();
  }

  if (fileInput) {
    fileInput.addEventListener("change", function () {
      addFiles(fileInput.files);
      fileInput.value = "";
    });
  }
  if (dropzone) {
    ["dragenter", "dragover"].forEach(function (ev) {
      dropzone.addEventListener(ev, function (e) {
        e.preventDefault();
        dropzone.classList.add("over");
      });
    });
    ["dragleave", "drop"].forEach(function (ev) {
      dropzone.addEventListener(ev, function (e) {
        e.preventDefault();
        dropzone.classList.remove("over");
      });
    });
    dropzone.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files) addFiles(e.dataTransfer.files);
    });
  }

  // Step navigation buttons
  form.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-go]");
    if (!btn) return;
    var target = Number(btn.getAttribute("data-go"));
    if (target > currentStep && !validateStep(currentStep)) return;
    showStep(target, true);
  });

  // Clear inline error & autosave on input/change
  form.addEventListener("input", function (e) {
    var box = e.target.closest("[data-f]");
    if (box) {
      box.classList.remove("bad");
      var err = box.querySelector(".err");
      if (err) err.textContent = "";
    }
    syncConditionals();
    saveDraft();
  });
  form.addEventListener("change", function (e) {
    var box = e.target.closest("[data-f]");
    if (box) {
      box.classList.remove("bad");
      var err = box.querySelector(".err");
      if (err) err.textContent = "";
    }
    syncConditionals();
    saveDraft();
  });

  // Submit handler
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validateStep(1)) { showStep(1, false); return; }
    if (!validateStep(2)) { showStep(2); return; }
    if (!validateStep(3)) { showStep(3); return; }

    var fd = new FormData();
    fd.append("formType", formType);
    Array.prototype.slice.call(form.elements).forEach(function (el) {
      if (!el.name || el.type === "file" || el.disabled) return;
      if (el.type === "radio") {
        if (el.checked) fd.append(el.name, el.value);
      } else if (el.type === "checkbox") {
        if (el.checked) fd.append(el.name, el.value || "true");
      } else {
        fd.append(el.name, el.value);
      }
    });
    selectedFiles.forEach(function (file) {
      fd.append("files", file, file.name);
    });

    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Submitting securely…";
    }
    if (bannerErrEl) {
      bannerErrEl.hidden = true;
      bannerErrEl.textContent = "";
    }

    fetch(endpoint, {
      method: "POST",
      body: fd,
      mode: "cors",
    })
      .then(function (res) {
        return res.json().then(function (json) { return { ok: res.ok, json: json }; });
      })
      .then(function (out) {
        if (!out.ok || !out.json || !out.json.ok) {
          var msg = (out.json && out.json.error) || "We could not submit your form. Please try again or email director@saarholdings.co.uk.";
          if (out.json && out.json.fields) {
            Object.keys(out.json.fields).forEach(function (k) { setFieldError(k, out.json.fields[k]); });
          }
          if (bannerErrEl) {
            bannerErrEl.textContent = msg;
            bannerErrEl.hidden = false;
          }
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.textContent = "Submit confidential enquiry";
          }
          return;
        }
        try { localStorage.removeItem(storageKey); } catch (_) {}
        var refEl = form.querySelector("[data-ref-code]");
        if (refEl) refEl.textContent = out.json.reference || "SAAR-RECEIVED";
        showStep(4, true);
      })
      .catch(function () {
        if (bannerErrEl) {
          bannerErrEl.textContent = "Network error while submitting. Your answers are still saved — please check your connection and try again, or email director@saarholdings.co.uk.";
          bannerErrEl.hidden = false;
        }
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = "Submit confidential enquiry";
        }
      });
  });

  // Copy reference button on success screen
  var copyBtn = form.querySelector("[data-copy-ref]");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var refEl = form.querySelector("[data-ref-code]");
      var text = refEl ? refEl.textContent : "";
      if (!text || !navigator.clipboard) return;
      navigator.clipboard.writeText(text).then(function () {
        copyBtn.textContent = "Copied";
        setTimeout(function () { copyBtn.textContent = "Copy reference"; }, 1800);
      }).catch(function () {});
    });
  }

  restoreDraft();
  syncConditionals();
  showStep(1);
})();
