/* ============================================================
   SAAR Holdings Ltd: site settings. Edit this file only.
   ============================================================ */
window.SAAR_CONFIG = {
  /* Asif Raza's photo. Upload the image to assets/img/ and put its path here,
     e.g. "assets/img/asif-raza.webp". Leave "" to show the initials avatar. */
  asifPhoto: "",

  /* Enquiry form. JSON or standard form fields are posted to the SAAR OS
     public enquiry endpoint. The server emails director@saarholdings.co.uk,
     copies operations@saarholdings.co.uk, and sends the confirmation. */
  form: {
    endpoint: "https://os.saarholdings.co.uk/api/public/enquiry"
  },

  /* Achievement Board.
     TODO (Harish): please confirm the 2027 targets below before relying on them publicly. */
  board: {
    "2026": {
      note: "Position at December 2026",
      evaluated: 56, companies: 2, projects: 2, team: 13, partners: 30, reach: 30,
      projectsNote: "Wrap Republic and Morning Crumbs, plus SAAR Intelligence in development",
      companiesNote: "SAAR Convenience Store Ltd and DENPAD Ltd",
      valuation: "£370k"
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
