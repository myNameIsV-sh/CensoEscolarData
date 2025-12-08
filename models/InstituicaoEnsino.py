class InstituicaoEnsino:
    def __init__(self, id, co_uf, no_uf, sg_uf, co_regiao, no_regiao, co_municipio, no_municipio, co_entidade,
                 no_entidade, co_mesorregiao, no_mesorregiao, co_microrregiao, no_microrregiao, nu_ano_censo,
                 qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof, qt_mat_eja, qt_mat_esp,
                 qt_mat_zr_na, qt_mat_zr_rur, qt_mat_zr_urb, qt_mat_total):
        # Dados geográficos
        self.co_uf = co_uf
        self.no_uf = no_uf
        self.sg_uf = sg_uf
        self.co_regiao = co_regiao
        self.no_regiao = no_regiao
        self.co_municipio = co_municipio
        self.no_municipio = no_municipio

        # Dados de regiões específicas
        self.co_mesorregiao = co_mesorregiao
        self.no_mesorregiao = no_mesorregiao
        self.co_microrregiao = co_microrregiao
        self.no_microrregiao = no_microrregiao

        # Dados da entidade
        self.co_entidade = co_entidade
        self.no_entidade = no_entidade
        self.nu_ano_censo = nu_ano_censo

        # Quantidades de matrículas - educação básica
        self.qt_mat_bas = qt_mat_bas
        self.qt_mat_inf = qt_mat_inf
        self.qt_mat_fund = qt_mat_fund
        self.qt_mat_med = qt_mat_med
        self.qt_mat_prof = qt_mat_prof
        self.qt_mat_eja = qt_mat_eja
        self.qt_mat_esp = qt_mat_esp

        # Quantidades de matrículas - zona
        self.qt_mat_zr_na = qt_mat_zr_na
        self.qt_mat_zr_rur = qt_mat_zr_rur
        self.qt_mat_zr_urb = qt_mat_zr_urb
        self.qt_mat_total = qt_mat_total

        # ID interno (para o banco de dados)
        self.id = id

    def __repr__(self):
        """Representação do objeto para debugging"""
        return (f"<InstituicaoEnsino(id={self.id}, "
                f"co_entidade={self.co_entidade}, "
                f"no_entidade='{self.no_entidade}', "
                f"municipio='{self.no_municipio}/{self.sg_uf}', "
                f"matriculas_total={self.qt_mat_total})>")

    def to_json(self):
        """Converte o objeto para um dicionário JSON serializável"""
        return {
            # Dados geográficos
            'co_uf': self.co_uf,
            'no_uf': self.no_uf,
            'sg_uf': self.sg_uf,
            'co_regiao': self.co_regiao,
            'no_regiao': self.no_regiao,
            'co_municipio': self.co_municipio,
            'no_municipio': self.no_municipio,

            # Dados de regiões específicas
            'co_mesorregiao': self.co_mesorregiao,
            'no_mesorregiao': self.no_mesorregiao,
            'co_microrregiao': self.co_microrregiao,
            'no_microrregiao': self.no_microrregiao,

            # Dados da entidade
            'co_entidade': self.co_entidade,
            'no_entidade': self.no_entidade,
            'nu_ano_censo': self.nu_ano_censo,

            # Quantidades de matrículas - educação básica
            'qt_mat_bas': self.qt_mat_bas,
            'qt_mat_inf': self.qt_mat_inf,
            'qt_mat_fund': self.qt_mat_fund,
            'qt_mat_med': self.qt_mat_med,
            'qt_mat_prof': self.qt_mat_prof,
            'qt_mat_eja': self.qt_mat_eja,
            'qt_mat_esp': self.qt_mat_esp,

            # Quantidades de matrículas - zona
            'qt_mat_zr_na': self.qt_mat_zr_na,
            'qt_mat_zr_rur': self.qt_mat_zr_rur,
            'qt_mat_zr_urb': self.qt_mat_zr_urb,
            'qt_mat_total': self.qt_mat_total,

            # ID interno
            'id': self.id
        }