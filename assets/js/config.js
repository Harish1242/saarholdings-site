/* ============================================================
   SAAR Holdings Ltd: site settings. Edit this file only.
   ============================================================ */
window.SAAR_CONFIG = {
  /* Asif Raza's photo. Upload the image to assets/img/ and put its path here,
     e.g. "assets/img/asif-raza.webp". Leave "" to show the initials avatar. */
  asifPhoto: "",

  /* Enquiry form backend (FormSubmit.co, free).
     Notifications go to `to` and are copied to `cc`; the enquirer gets `autoresponse`.
     One-time step: the first submission sends an "Activate Form" email to director@;
     click it once and every later enquiry is delivered. */
  form: {
    endpoint: "https://formsubmit.co/ajax/director@saarholdings.co.uk",
    cc: "operations@saarholdings.co.uk",
    autoresponse: "Thank you for contacting SAAR Holdings Ltd. We have received your enquiry and a director will reply within one working day. If it is urgent, call +44 7359 574175. We build. We hold. We grow."
  },

  /* Achievement Board.
     TODO (Harish): please confirm the 2027 targets below before relying on them publicly. */
  board: {
    "2026": {
      note: "Position at December 2026",
      evaluated: 56, companies: 2, projects: 2, team: 13, partners: 30, reach: 30,
      projectsNote: "Wrap Republic and Morning Crumbs, plus SAAR Intelligence in development",
      companiesNote: "SAAR Convenience Store Ltd and DENPAD Ltd",
      valuation: "£300k"
    },
    "2027": {
      note: "Targets for 2027 (to be confirmed by the board)",
      evaluated: 100, companies: 4, projects: 4, team: 30, partners: 50, reach: 40,
      projectsNote: "New formats rolled out from the current pipeline",
      companiesNote: "Two further companies added to the group",
      valuation: null /* no valuation target is published */
    }
  }
};
