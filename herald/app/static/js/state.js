/// <reference path="../js/editor.js" />

// Единое состояние редактора (раздел 5.3 ТЗ).
// Источник истины — серверная модель; клиент хранит только копию для рендеринга.
const state = {
  project_id: null,
  name: "Герб без названия",
  created: null,
  modified: null,
  canvas: { width: 1600, height: 2200 },
  shield: { library_id: "french", x: 300, y: 550, width: 1000, height: 1250 },
  field: {
    shield_type: "french",
    division: "none",
    division_param: 0.5,
    parts: [{ tincture: "gules" }],
  },
  layers: [],
  device: { motd: null, ribbon_type: "plain" },
  external_heraldry: {
    crown: null,
    helmet: null,
    mantling: null,
    burrelet: null,
    crest: null,
    supporters: [],
  },
  seed: null,
  embedded_assets: {},
};