CREATE TABLE IF NOT EXISTS microdados_ed_basica (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    co_uf INTEGER,
    no_uf TEXT,
    co_regiao INTEGER, -- 25
    no_regiao TEXT, -- Nordeste
    co_municipio INTEGER,
    no_municipio TEXT,
    co_entidade INTEGER,
    no_entidade TEXT,
    qt_mat_bas INTEGER,
    qt_mat_inf INTEGER,
    qt_mat_fund INTEGER,
    qt_mat_med INTEGER,
    qt_mat_prof INTEGER,
    qt_mat_eja INTEGER,
    qt_mat_esp INTEGER
);