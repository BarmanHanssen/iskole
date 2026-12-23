export default {
  someSidebar: [
    {
      type: 'doc',
      id: 'oversikt',
    },
    {
      type: 'doc',
      id: 'elev',
    },
    {
      type: 'doc',
      id: 'forelder',
    },
    {
      type: 'category',
      label: 'Søkerportal',
      items: ['sp_oversikt','sp_registrering','sp_foreldre','sp_personalia','sp_soknad','sp_behandling','sp_interessent','sp_feilsoking'],
    },
    {
      type: 'category',
      label: 'Mine sider',
      items: ['ms_startside','ms_timeplan','ms_fravaer','ms_meldinger','ms_bulleteng','ms_dokumenter','ms_vurderinger','ms_karakterer','ms_yrkesfaglig_fordypning','ms_arsplan','ms_elever',
      'ms_elevsamtaler','ms_orden_atferd','ms_elevmappe','ms_brev','ms_iop','ms_permisjon','ms_rapporter','ms_internat',
      'ms_logg','ms_utlaan','ms_bibliotek','ms_personalia','ms_eget_fravaer','ms_tilgang','ms_skolerute','ms_planperiode'],
    },
    {
      type: 'category',
      label: 'Grunnlagsdata',
      items: ['gd_skole','gd_rom','gd_planperiode','gd_skolerute','gd_utdanningsprogram','gd_fag','gd_klasse','gd_fagklasse','gd_grupper'
      ,'gd_ressurs_kontaktlaerer','gd_sokerportal','gd_samtykkeskjema','gd_soknader','gd_oppslagsdata'],
    },
    {
      type: 'category',
      label: 'Time- og fagfordeling',
      items: ['tf_klassefag','tf_gruppefag','tf_andre_ressurser','tf_stillingsstorrelser','tf_rapporter'],
    },
    {
      type: 'category',
      label: 'Timeplan',
      items: ['timeplan_time','timeplan_reserver','timeplan_definer_blokknr','timeplan_blokknr_gruppefag'
          ,'timeplan_timeplanlegge_klasse','timeplan_vikar_i_fag','timeplan_kopiering','timeplan_rapporter'],
    },
    {
      type: 'category',
      label: 'Elevadmin',
      items: ['ea_oversikt','ea_sokere','ea_elev','ea_kontaktlaerer','ea_fag','ea_kardok','ea_kar_fam','ea_elevmappe','ea_vitnemaal'
          ,'ea_kompetansebevis','ea_vigo','ea_skyss','ea_sfo','ea_passord_foreldre','ms_foto','ea_samtykker','ea_soknader','ea_brukernavn','ea_oppflytting','ea_sdir','ea_rapporter'],
    },
    {
      type: 'category',
      label: 'Personal',
      items: ['p_ansatt','p_fravaer','p_grupper','ms_foto','p_brukernavn','p_oppslagsdata','p_rapporter'],
    },
    {
      type: 'category',
      label: 'Internat',
      items: ['in_internat','in_utleie','in_rapporter'],
    },
    {
      type: 'category',
      label: 'Utlån',
      items: ['ut_pcregister','ut_bibliotek'],
    },
    {
      type: 'category',
      label: 'Eksamen',
      items: ['eks_startside','eks_oppmelding','eks_klage','eks_prover','eks_sensor','eks_eksamenssted','eks_rapporter','eks_pas'],
    },
    {
      type: 'category',
      label: 'Arkiv',
      items: ['ark_oversikt','ark_ta_i_bruk','ark_elevarkiv','ark_saker','ark_sok','ark_tilarkivering','ark_fra_elevmappe','ark_tilgang'
          ,'ark_forvalte','ark_administrasjon'],
    },
    {
      type: 'category',
      label: 'Emner',
      items: ['timeplanlegging','soknader','plagiatkontroll','valg_programfag'],
    },
  ],
};
