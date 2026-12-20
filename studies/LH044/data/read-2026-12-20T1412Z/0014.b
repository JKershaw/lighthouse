<!DOCTYPE html>
<html class="gl-system ui-gray with-top-bar with-header page-with-panels  user-logged-out" lang="en">
<head prefix="og: http://ogp.me/ns#">
<meta charset="utf-8">
<meta content="IE=edge" http-equiv="X-UA-Compatible">
<meta content="width=device-width, initial-scale=1" name="viewport">
<title>GNOME / gtk · GitLab</title>
<link as="font" crossorigin="" href="/assets/gitlab-sans/GitLabSans-9892dc17af892e03de41625c0ee325117a3b8ee4ba6005f3a3eac68510030aed.woff2" rel="preload">
<link as="font" crossorigin="" href="/assets/gitlab-sans/GitLabSans-Italic-f96f17332d67b21ada2dfba5f0c0e1d5801eab99330472057bf18edd93d4ccf7.woff2" rel="preload">
<link as="font" crossorigin="" href="/assets/gitlab-mono/GitLabMono-29c2152dac8739499dd0fe5cd37a486ebcc7d4798c9b6d3aeab65b3172375b05.woff2" rel="preload">
<link as="font" crossorigin="" href="/assets/gitlab-mono/GitLabMono-Italic-af36701a2188df32a9dcea12e0424c380019698d4f76da9ad8ea2fd59432cf83.woff2" rel="preload">

<script>
//<![CDATA[
window.gon={};gon.api_version="v4";gon.default_avatar_url="https://gitlab.gnome.org/assets/no_avatar-849f9c04a3a0d0cea2424ae97b27447dc64a7dbfae83c036c45b403392f0e8ba.png";gon.max_file_size=500;gon.asset_host=null;gon.relative_url_root="";gon.user_color_mode="gl-system";gon.user_color_scheme="white";gon.user_dark_color_scheme="dark";gon.markdown_surround_selection=null;gon.markdown_automatic_lists=null;gon.markdown_maintain_indentation=null;gon.math_rendering_limits_enabled=true;gon.recaptcha_api_server_url="https://www.recaptcha.net/recaptcha/api.js";gon.recaptcha_sitekey="6Lfhei8UAAAAAKwEVuEwxJX09r0AGdMm-DUTWNAQ";gon.gitlab_url="https://gitlab.gnome.org";gon.promo_url="https://about.gitlab.com";gon.forum_url="https://forum.gitlab.com";gon.docs_url="https://docs.gitlab.com";gon.revision="f3356b5e693";gon.feature_category="groups_and_projects";gon.gitlab_logo="/assets/gitlab_logo-2957169c8ef64c58616a1ac3f4fc626e8a35ce4eb3ed31bb0d873712f2a041a0.png";gon.secure=true;gon.sprite_icons="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg";gon.sprite_file_icons="/assets/file_icons/file_icons-90de312d3dbe794a19dee8aee171f184ff69ca9c9cf9fe37e8b254e84c3a1543.svg";gon.illustrations_path="/assets/illustrations-abf0747f9891deb08a469a5f72715538ac6f7b700051333c9c5d86bffcbd1fc3.svg";gon.emoji_sprites_css_path="/assets/emoji_sprites-b3b28849b403d04e166be59f8b522445fa8397e605ab649337c5a419fb564cc5.css";gon.emoji_backend_version=4;gon.test_env=false;gon.disable_animations=null;gon.suggested_label_colors={"#cc338b":"Magenta-pink","#dc143c":"Crimson","#c21e56":"Rose red","#cd5b45":"Dark coral","#ed9121":"Carrot orange","#eee600":"Titanium yellow","#009966":"Green-cyan","#8fbc8f":"Dark sea green","#6699cc":"Blue-gray","#e6e6fa":"Lavender","#9400d3":"Dark violet","#330066":"Deep violet","#36454f":"Charcoal grey","#808080":"Gray"};gon.first_day_of_week=1;gon.time_display_relative=true;gon.time_display_format=0;gon.ee=false;gon.jh=false;gon.dot_com=false;gon.uf_error_prefix="UF";gon.pat_prefix="ggopat";gon.aggregation_max_page_size=500;gon.fluid_layout=false;gon.keyboard_shortcuts_enabled=true;gon.emoji_autocomplete_enabled=true;gon.broadcast_message_dismissal_path=null;gon.diagramsnet_url="https://embed.diagrams.net";gon.features={"uiForOrganizations":false,"pageBreadcrumbsInTopBar":false,"orgSwitcher":false,"findAndReplace":false,"removeMonitorMetrics":true,"workItemsClientSideBoards":false,"hideUnpinnedSidebarItems":false,"workItemFeaturesField":true,"allowIframesInMarkdown":false,"markdownPlaceholders":false,"pageSpecificStyles":false};
//]]>
</script>

<script>
//<![CDATA[
const root = document.documentElement;
if (window.matchMedia('(prefers-color-scheme: dark)').matches) {
  root.classList.add('gl-dark');
}

window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
  if (e.matches) {
    root.classList.add('gl-dark');
  } else {
    root.classList.remove('gl-dark');
  }
});

//]]>
</script>
<script>
//<![CDATA[
var gl = window.gl || {};
gl.startup_calls = {"/GNOME/gtk/-/refs/main/logs_tree/?format=json\u0026offset=0\u0026ref_type=HEADS":{},"/GNOME/gtk/-/blob/main/README.md?format=json\u0026ref_type=heads\u0026viewer=rich":{}};
gl.startup_graphql_calls = [{"query":"# @feature_category: source_code_management\nquery pathLastCommit($projectPath: ID!, $path: String, $ref: String!, $refType: RefType) {\n  project(fullPath: $projectPath) {\n    __typename\n    id\n    repository {\n      __typename\n      lastCommit(path: $path, ref: $ref, refType: $refType) {\n        __typename\n        id\n        sha\n        title\n        titleHtml\n        descriptionHtml\n        message\n        webPath\n        committerName\n        committerEmail\n        committedDate\n        authoredDate\n        authorName\n        authorEmail\n        authorGravatar\n        author {\n          __typename\n          id\n          name\n          avatarUrl\n          webPath\n        }\n        signature {\n          __typename\n          ... on GpgSignature {\n            gpgKeyPrimaryKeyid\n            verificationStatus\n          }\n          ... on X509Signature {\n            verificationStatus\n            x509Certificate {\n              id\n              subject\n              subjectKeyIdentifier\n              x509Issuer {\n                id\n                subject\n                subjectKeyIdentifier\n              }\n            }\n          }\n          ... on SshSignature {\n            verificationStatus\n            keyFingerprintSha256\n          }\n        }\n        pipelines(ref: $ref, first: 1) {\n          __typename\n          edges {\n            __typename\n            node {\n              __typename\n              id\n              detailedStatus {\n                __typename\n                id\n                detailsPath\n                icon\n                text\n              }\n            }\n          }\n        }\n      }\n    }\n  }\n}\n","variables":{"projectPath":"GNOME/gtk","ref":"main","path":""}}];

if (gl.startup_calls && window.fetch) {
  Object.keys(gl.startup_calls).forEach(apiCall => {
   gl.startup_calls[apiCall] = {
      fetchCall: fetch(apiCall, {
        // Emulate XHR for Rails AJAX request checks
        headers: {
          'X-Requested-With': 'XMLHttpRequest'
        },
        // fetch won’t send cookies in older browsers, unless you set the credentials init option.
        // We set to `same-origin` which is default value in modern browsers.
        // See https://github.com/whatwg/fetch/pull/585 for more information.
        credentials: 'same-origin'
      })
    };
  });
}
if (gl.startup_graphql_calls && window.fetch) {
  const headers = {"X-CSRF-Token":"a_OyS2gzSm4jPw1e7Lvhm6rCf3GyJp-RsjyoYX5S4Hqr2tSdHhhjedcWG3AdKrC3FXdOoLKNI0kvlgTdyry_qA","x-gitlab-feature-category":"groups_and_projects"};
  const url = `https://gitlab.gnome.org/api/graphql`

  const opts = {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...headers,
    }
  };

  gl.startup_graphql_calls = gl.startup_graphql_calls.map(call => ({
    ...call,
    fetchCall: fetch(url, {
      ...opts,
      credentials: 'same-origin',
      body: JSON.stringify(call)
    })
  }))
}


//]]>
</script>



<meta content="light dark" name="color-scheme">
<link rel="stylesheet" href="/assets/application-df5bda75fdb94e7f3e9e97781f24b25015267fef9c8ef3211582a22b5ea85b20.css" media="(prefers-color-scheme: light)" />
<link rel="stylesheet" href="/assets/application_dark-9dd677c6a298fab7e531dba016fb0a735940f68684f595a6e3714658bace6b32.css" media="(prefers-color-scheme: dark)" />
<link rel="stylesheet" href="/assets/page_bundles/project-151a9817a5025101a378cb819b101dbf41d71ef89fc7854f61a94839702fe9f5.css" /><link rel="stylesheet" href="/assets/page_bundles/tree-7b67aca2f82c51b641848341366e88a3147232a62a6a1827c0e9db130b16e82c.css" /><link rel="stylesheet" href="/assets/page_bundles/commit_description-9e7efe20f0cef17d0606edabfad0418e9eb224aaeaa2dae32c817060fa60abcc.css" /><link rel="stylesheet" href="/assets/page_bundles/projects-e92cc37bd5ca9eb9e6aba38cff827c4af6b78a0160510ae2416cd83acf9a2da7.css" /><link rel="stylesheet" href="/assets/page_bundles/design_management-7f46da841f39673afa8cb0c263561c7ed7ba5bb19b8d0a13b37215783c4c904d.css" /><link rel="stylesheet" href="/assets/page_bundles/issuable_list-2011c09d156c199953618a4f91d5e4977cbe0e55950809e0520ff63f69a4a658.css" /><link rel="stylesheet" href="/assets/page_bundles/issues_list-1d9cdbbaf9469f9073c410dc7a7f2543b02071773aa332daf63803eaaec87e62.css" /><link rel="stylesheet" href="/assets/page_bundles/issues_show-ec954ae4932e0bfe7383adee3c75f53c5985c6edea62c7ae4370cb1f6e85a91a.css" /><link rel="stylesheet" href="/assets/page_bundles/notes_shared-80d039cfdb92eed90319ba1bdbb1dabaf7bc8b543e73f33d4220f670654a1546.css" /><link rel="stylesheet" href="/assets/page_bundles/work_items-30f28543d983bf5c7928f79cdcb693d7c7f00693c97e291e572bd70a50c197c7.css" />
<link rel="stylesheet" href="/assets/tailwind-879f3bf274471894e1cfadbe48d904f3a6d45b59f2264ee1d6cf47c45a0e712b.css" />


<link rel="stylesheet" href="/assets/fonts-deb7ad1d55ca77c0172d8538d53442af63604ff490c74acc2859db295c125bdb.css" />
<link rel="stylesheet" href="/assets/highlight/themes/white-2512b051af2aba63354e3a6e6b8a574e666261ddbe54bd95982cd545577c0f9b.css" media="(prefers-color-scheme: light)" />
<link rel="stylesheet" href="/assets/highlight/themes/dark-2cd9f35b637538c7bbc5f728be89f8c7974eb1ad73216406c15852cf2581206c.css" media="(prefers-color-scheme: dark)" />

<script src="/assets/webpack/runtime.9d8691e9.bundle.js" defer="defer"></script>
<script src="/assets/webpack/framework.2e4fe7c2.chunk.js" defer="defer"></script>
<script src="/assets/webpack/tracker.663eadd4.chunk.js" defer="defer"></script>
<script>
//<![CDATA[
window.snowplowOptions = {"namespace":"gl","hostname":"gitlab.gnome.org:443","postPath":"/-/collect_events","forceSecureTracker":true,"appId":"gitlab_sm"};
gl = window.gl || {};
gl.snowplowStandardContext = {"schema":"iglu:com.gitlab/gitlab_standard/jsonschema/1-1-8","data":{"environment":"self-managed","source":"gitlab-rails","client_type":"browser","correlation_id":"01MA9WQWGGHMN19SZPC7N0W7M2","extra":{},"user_id":null,"global_user_id":null,"user_type":null,"is_gitlab_team_member":null,"namespace_id":8,"ultimate_parent_namespace_id":8,"project_id":665,"feature_enabled_by_namespace_ids":null,"realm":"self-managed","deployment_type":"self-managed","context_generated_at":"2026-12-20T14:12:26.327Z","organization_id":1}};
gl.snowplowPseudonymizedPageUrl = "https://gitlab.gnome.org/namespace8/project665";
gl.maskedDefaultReferrerUrl = null;
gl.ga4MeasurementId = 'G-ENFH3X7M5Y';
gl.duoEvents = [];
gl.onlySendDuoEvents = false;


//]]>
</script>



<script src="/assets/webpack/vue3_runtime.0e984f22.chunk.js" defer="defer"></script>
<script src="/assets/webpack/gitlab_ui.cbb24b87.chunk.js" defer="defer"></script>
<script src="/assets/webpack/main_shared.7416d1a0.chunk.js" defer="defer"></script>
<script src="/assets/webpack/92933.6581aae8.chunk.js" defer="defer"></script>
<script src="/assets/webpack/81957.638ad2ab.chunk.js" defer="defer"></script>
<script src="/assets/webpack/33480.6df4a556.chunk.js" defer="defer"></script>
<script src="/assets/webpack/74309.44aa4a89.chunk.js" defer="defer"></script>
<script src="/assets/webpack/6368.b30463b3.chunk.js" defer="defer"></script>
<script src="/assets/webpack/69065.2ed45bd0.chunk.js" defer="defer"></script>
<script src="/assets/webpack/super_sidebar.7b3ad2fc.chunk.js" defer="defer"></script>
<script src="/assets/webpack/main.2c3bf2cb.chunk.js" defer="defer"></script>
<script src="/assets/webpack/55652.47759675.chunk.js" defer="defer"></script>
<script src="/assets/webpack/54908.904e779b.chunk.js" defer="defer"></script>
<script src="/assets/webpack/73773.f1362611.chunk.js" defer="defer"></script>
<script src="/assets/webpack/73048.e128dee9.chunk.js" defer="defer"></script>
<script src="/assets/webpack/14458.cc06190a.chunk.js" defer="defer"></script>
<script src="/assets/webpack/56764.860c6662.chunk.js" defer="defer"></script>
<script src="/assets/webpack/47974.7ebc70f3.chunk.js" defer="defer"></script>
<script src="/assets/webpack/11952.5a054c74.chunk.js" defer="defer"></script>
<script src="/assets/webpack/63027.7941c103.chunk.js" defer="defer"></script>
<script src="/assets/webpack/pages.projects.show.e2519efd.chunk.js" defer="defer"></script>

<meta content="object" property="og:type">
<meta content="GitLab" property="og:site_name">
<meta content="GNOME / gtk · GitLab" property="og:title">
<meta content="GTK is a multi-platform toolkit for creating graphical user interfaces." property="og:description">
<meta content="https://gitlab.gnome.org/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339" property="og:image">
<meta content="64" property="og:image:width">
<meta content="64" property="og:image:height">
<meta content="https://gitlab.gnome.org/GNOME/gtk" property="og:url">
<meta content="summary" property="twitter:card">
<meta content="GNOME / gtk · GitLab" property="twitter:title">
<meta content="GTK is a multi-platform toolkit for creating graphical user interfaces." property="twitter:description">
<meta content="https://gitlab.gnome.org/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339" property="twitter:image">

<meta name="csrf-param" content="authenticity_token" />
<meta name="csrf-token" content="IRaAsz0FpbaQnO-uw-fd-2Tcxd4QkuTo5OQCu1Px_PLhP-ZlSy6MoWS1-YAydozX22n0DxA5WDB5Tq4H5x-jIA" />
<meta name="csp-nonce" />
<meta name="action-cable-url" content="/-/cable" />
<link crossorigin="use-credentials" href="/-/manifest.json" rel="manifest">
<link rel="icon" type="image/png" href="/uploads/-/system/appearance/favicon/1/GnomeLogoVertical.svg.png" id="favicon" data-original-href="/uploads/-/system/appearance/favicon/1/GnomeLogoVertical.svg.png" />
<link rel="apple-touch-icon" type="image/x-icon" href="/assets/apple-touch-icon-b049d4bc0dd9626f31db825d61880737befc7835982586d015bded10b4435460.png" />
<link crossorigin="use-credentials" href="/search/opensearch.xml" rel="search" title="Search GitLab" type="application/opensearchdescription+xml">
<link rel="alternate" type="application/atom+xml" title="gtk activity" href="/GNOME/gtk.atom" />




<meta content="GTK is a multi-platform toolkit for creating graphical user interfaces." name="description">
<meta content="#ECECEF" media="(prefers-color-scheme: light)" name="theme-color">
<meta content="#232227" media="(prefers-color-scheme: dark)" name="theme-color">
</head>

<body class="tab-width-8 gl-browser-generic gl-platform-other" data-group="GNOME" data-group-full-path="GNOME" data-namespace-id="8" data-page="projects:show" data-page-type-id="gtk" data-project="gtk" data-project-full-path="GNOME/gtk" data-project-id="665">
<div id="js-tooltips-container"></div>

<script>
//<![CDATA[
gl = window.gl || {};
gl.client = {"isGeneric":true,"isOther":true};


//]]>
</script>


<header class="super-topbar js-super-topbar"></header>
<div class="layout-page js-page-layout page-with-super-sidebar">
<script>
//<![CDATA[
const outer = document.createElement('div');
outer.style.visibility = 'hidden';
outer.style.overflow = 'scroll';
document.body.appendChild(outer);
const inner = document.createElement('div');
outer.appendChild(inner);
const scrollbarWidth = outer.offsetWidth - inner.offsetWidth;
outer.parentNode.removeChild(outer);
document.documentElement.style.setProperty('--scrollbar-width', `${scrollbarWidth}px`);

//]]>
</script><aside class="js-super-sidebar super-sidebar super-sidebar-loading" data-command-palette="{&quot;project_files_url&quot;:&quot;/GNOME/gtk/-/files/main?format=json&quot;,&quot;project_blob_url&quot;:&quot;/GNOME/gtk/-/blob/main&quot;}" data-is-saas="false" data-sidebar="{&quot;is_logged_in&quot;:false,&quot;compare_plans_url&quot;:&quot;https://about.gitlab.com/pricing&quot;,&quot;current_menu_items&quot;:[{&quot;id&quot;:&quot;project_overview&quot;,&quot;title&quot;:&quot;gtk&quot;,&quot;avatar&quot;:&quot;/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339&quot;,&quot;entity_id&quot;:665,&quot;link&quot;:&quot;/GNOME/gtk&quot;,&quot;link_classes&quot;:&quot;shortcuts-project&quot;,&quot;is_active&quot;:true},{&quot;id&quot;:&quot;manage_menu&quot;,&quot;title&quot;:&quot;Manage&quot;,&quot;icon&quot;:&quot;users&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/activity&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;activity&quot;,&quot;title&quot;:&quot;Activity&quot;,&quot;link&quot;:&quot;/GNOME/gtk/activity&quot;,&quot;link_classes&quot;:&quot;shortcuts-project-activity&quot;,&quot;description&quot;:&quot;See what your team is working on&quot;,&quot;library_icon&quot;:&quot;history&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;members&quot;,&quot;title&quot;:&quot;Members&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/project_members&quot;,&quot;description&quot;:&quot;Manage who has access and what they can do&quot;,&quot;library_icon&quot;:&quot;users&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;labels&quot;,&quot;title&quot;:&quot;Labels&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/labels&quot;,&quot;description&quot;:&quot;Categorize work with consistent labels&quot;,&quot;library_icon&quot;:&quot;labels&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;plan_menu&quot;,&quot;title&quot;:&quot;Plan&quot;,&quot;icon&quot;:&quot;planning&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/work_items&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;project_issue_list&quot;,&quot;title&quot;:&quot;Work items&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/work_items&quot;,&quot;link_classes&quot;:&quot;shortcuts-issues has-sub-items&quot;,&quot;pill_count_field&quot;:&quot;openWorkItemsCount&quot;,&quot;pill_count_dynamic&quot;:false,&quot;description&quot;:&quot;Plan, track, and manage work in one place&quot;,&quot;library_icon&quot;:&quot;work-items&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;boards&quot;,&quot;title&quot;:&quot;Issue boards&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/boards&quot;,&quot;link_classes&quot;:&quot;shortcuts-issue-boards&quot;,&quot;description&quot;:&quot;Manage work on kanban-style boards&quot;,&quot;library_icon&quot;:&quot;work-item-issue-board&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;milestones&quot;,&quot;title&quot;:&quot;Milestones&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/milestones&quot;,&quot;description&quot;:&quot;Plan releases in time-based phases&quot;,&quot;library_icon&quot;:&quot;milestone&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;project_wiki&quot;,&quot;title&quot;:&quot;Wiki&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/wikis&quot;,&quot;link_classes&quot;:&quot;shortcuts-wiki&quot;,&quot;description&quot;:&quot;Create and manage documentation&quot;,&quot;library_icon&quot;:&quot;book&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;code_menu&quot;,&quot;title&quot;:&quot;Code&quot;,&quot;icon&quot;:&quot;code&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/merge_requests&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;project_merge_request_list&quot;,&quot;title&quot;:&quot;Merge requests&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/merge_requests&quot;,&quot;link_classes&quot;:&quot;shortcuts-merge_requests&quot;,&quot;pill_count_field&quot;:&quot;openMergeRequestsCount&quot;,&quot;pill_count_dynamic&quot;:false,&quot;description&quot;:&quot;Review and collaborate on code changes&quot;,&quot;library_icon&quot;:&quot;merge-request&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;files&quot;,&quot;title&quot;:&quot;Repository&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/tree/main&quot;,&quot;link_classes&quot;:&quot;shortcuts-tree&quot;,&quot;description&quot;:&quot;Browse and manage repository files and code&quot;,&quot;library_icon&quot;:&quot;repository&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;branches&quot;,&quot;title&quot;:&quot;Branches&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/branches&quot;,&quot;description&quot;:&quot;Manage project branches and branch protection&quot;,&quot;library_icon&quot;:&quot;branch&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;commits&quot;,&quot;title&quot;:&quot;Commits&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/commits/main?ref_type=heads&quot;,&quot;link_classes&quot;:&quot;shortcuts-commits&quot;,&quot;description&quot;:&quot;View commit history and changes&quot;,&quot;library_icon&quot;:&quot;commit&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;tags&quot;,&quot;title&quot;:&quot;Tags&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/tags&quot;,&quot;description&quot;:&quot;Create and manage release tags&quot;,&quot;library_icon&quot;:&quot;tag&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;graphs&quot;,&quot;title&quot;:&quot;Repository graph&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/network/main?ref_type=heads&quot;,&quot;link_classes&quot;:&quot;shortcuts-network&quot;,&quot;description&quot;:&quot;Visualize commit history and branches&quot;,&quot;library_icon&quot;:&quot;repository-graph&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;compare&quot;,&quot;title&quot;:&quot;Compare revisions&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/compare?from=main\u0026to=main&quot;,&quot;description&quot;:&quot;Compare changes between revisions&quot;,&quot;library_icon&quot;:&quot;comparison&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;project_snippets&quot;,&quot;title&quot;:&quot;Snippets&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/snippets&quot;,&quot;link_classes&quot;:&quot;shortcuts-snippets&quot;,&quot;description&quot;:&quot;Store and share code snippets&quot;,&quot;library_icon&quot;:&quot;snippet&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;build_menu&quot;,&quot;title&quot;:&quot;Build&quot;,&quot;icon&quot;:&quot;rocket&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/pipelines&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;pipelines&quot;,&quot;title&quot;:&quot;Pipelines&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/pipelines&quot;,&quot;link_classes&quot;:&quot;shortcuts-pipelines&quot;,&quot;description&quot;:&quot;Automate your build and deployment process&quot;,&quot;library_icon&quot;:&quot;pipeline&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;jobs&quot;,&quot;title&quot;:&quot;Jobs&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/jobs&quot;,&quot;link_classes&quot;:&quot;shortcuts-builds&quot;,&quot;description&quot;:&quot;Monitor build tasks and their results&quot;,&quot;library_icon&quot;:&quot;job&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;pipeline_schedules&quot;,&quot;title&quot;:&quot;Pipeline schedules&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/pipeline_schedules&quot;,&quot;link_classes&quot;:&quot;shortcuts-builds&quot;,&quot;description&quot;:&quot;Run your automation on a recurring schedule&quot;,&quot;library_icon&quot;:&quot;pipeline-schedule&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;artifacts&quot;,&quot;title&quot;:&quot;Artifacts&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/artifacts&quot;,&quot;link_classes&quot;:&quot;shortcuts-builds&quot;,&quot;description&quot;:&quot;Access build outputs and compiled binaries&quot;,&quot;library_icon&quot;:&quot;doc-compressed&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;deploy_menu&quot;,&quot;title&quot;:&quot;Deploy&quot;,&quot;icon&quot;:&quot;deployments&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/releases&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;releases&quot;,&quot;title&quot;:&quot;Releases&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/releases&quot;,&quot;link_classes&quot;:&quot;shortcuts-deployments-releases&quot;,&quot;description&quot;:&quot;Create and manage project releases&quot;,&quot;library_icon&quot;:&quot;release&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;container_registry&quot;,&quot;title&quot;:&quot;Container registry&quot;,&quot;link&quot;:&quot;/GNOME/gtk/container_registry&quot;,&quot;description&quot;:&quot;Store and deploy container images&quot;,&quot;library_icon&quot;:&quot;container-image&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;model_registry&quot;,&quot;title&quot;:&quot;Model registry&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/ml/models&quot;,&quot;description&quot;:&quot;Store and manage machine learning models&quot;,&quot;library_icon&quot;:&quot;model-registry&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;operations_menu&quot;,&quot;title&quot;:&quot;Operate&quot;,&quot;icon&quot;:&quot;cloud-pod&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/environments&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;environments&quot;,&quot;title&quot;:&quot;Environments&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/environments&quot;,&quot;link_classes&quot;:&quot;shortcuts-environments&quot;,&quot;description&quot;:&quot;Manage staging and production deployments&quot;,&quot;library_icon&quot;:&quot;environment&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;monitor_menu&quot;,&quot;title&quot;:&quot;Monitor&quot;,&quot;icon&quot;:&quot;monitor&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/incidents&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;incidents&quot;,&quot;title&quot;:&quot;Incidents&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/incidents&quot;,&quot;description&quot;:&quot;Manage incident response and resolution&quot;,&quot;library_icon&quot;:&quot;work-item-incident&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;service_desk&quot;,&quot;title&quot;:&quot;Service Desk&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/issues/service_desk&quot;,&quot;description&quot;:&quot;Handle customer support requests by email&quot;,&quot;library_icon&quot;:&quot;service-desk&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false},{&quot;id&quot;:&quot;analyze_menu&quot;,&quot;title&quot;:&quot;Analyze&quot;,&quot;icon&quot;:&quot;chart&quot;,&quot;avatar_shape&quot;:&quot;rect&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/value_stream_analytics&quot;,&quot;is_active&quot;:false,&quot;items&quot;:[{&quot;id&quot;:&quot;cycle_analytics&quot;,&quot;title&quot;:&quot;Value stream analytics&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/value_stream_analytics&quot;,&quot;link_classes&quot;:&quot;shortcuts-project-cycle-analytics&quot;,&quot;description&quot;:&quot;Analyze value stream and cycle time&quot;,&quot;library_icon&quot;:&quot;value-stream-analytics&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;contributors&quot;,&quot;title&quot;:&quot;Contributor analytics&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/graphs/main?ref_type=heads&quot;,&quot;description&quot;:&quot;View member contributions and activity&quot;,&quot;library_icon&quot;:&quot;contributor-analytics&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;ci_cd_analytics&quot;,&quot;title&quot;:&quot;CI/CD analytics&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/pipelines/charts&quot;,&quot;description&quot;:&quot;Analyze CI/CD pipeline performance&quot;,&quot;library_icon&quot;:&quot;cicd-analytics&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;repository_analytics&quot;,&quot;title&quot;:&quot;Repository analytics&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/graphs/main/charts&quot;,&quot;link_classes&quot;:&quot;shortcuts-repository-charts&quot;,&quot;description&quot;:&quot;Analyze repository coverage and statistics&quot;,&quot;library_icon&quot;:&quot;repository-analytics&quot;,&quot;is_active&quot;:false},{&quot;id&quot;:&quot;model_experiments&quot;,&quot;title&quot;:&quot;Model experiments&quot;,&quot;link&quot;:&quot;/GNOME/gtk/-/ml/experiments&quot;,&quot;description&quot;:&quot;Track and manage machine learning experiments&quot;,&quot;library_icon&quot;:&quot;machine-learning&quot;,&quot;is_active&quot;:false}],&quot;separated&quot;:false}],&quot;current_context_header&quot;:&quot;Project&quot;,&quot;support_path&quot;:&quot;https://support.gitlab.com&quot;,&quot;display_whats_new&quot;:false,&quot;show_version_check&quot;:null,&quot;search&quot;:{&quot;search_context&quot;:{&quot;group&quot;:{&quot;id&quot;:8,&quot;name&quot;:&quot;GNOME&quot;,&quot;full_name&quot;:&quot;GNOME&quot;},&quot;group_metadata&quot;:{&quot;issues_path&quot;:&quot;/groups/GNOME/-/issues&quot;,&quot;mr_path&quot;:&quot;/groups/GNOME/-/merge_requests&quot;},&quot;project&quot;:{&quot;id&quot;:665,&quot;name&quot;:&quot;gtk&quot;},&quot;project_metadata&quot;:{&quot;mr_path&quot;:&quot;/GNOME/gtk/-/merge_requests&quot;,&quot;issues_path&quot;:&quot;/GNOME/gtk/-/issues&quot;},&quot;code_search&quot;:true,&quot;ref&quot;:&quot;main&quot;,&quot;scope&quot;:null,&quot;for_snippets&quot;:null}},&quot;panel_type&quot;:&quot;project&quot;,&quot;shortcut_links&quot;:[{&quot;title&quot;:&quot;Snippets&quot;,&quot;href&quot;:&quot;/explore/snippets&quot;,&quot;css_class&quot;:&quot;dashboard-shortcuts-snippets&quot;},{&quot;title&quot;:&quot;Groups&quot;,&quot;href&quot;:&quot;/explore/groups&quot;,&quot;css_class&quot;:&quot;dashboard-shortcuts-groups&quot;},{&quot;title&quot;:&quot;Projects&quot;,&quot;href&quot;:&quot;/explore/projects&quot;,&quot;css_class&quot;:&quot;dashboard-shortcuts-projects&quot;}],&quot;has_terms&quot;:true,&quot;allow_signup&quot;:&quot;false&quot;,&quot;pinned_items&quot;:[&quot;project_overview&quot;,&quot;members&quot;,&quot;project_issue_list&quot;,&quot;branches&quot;,&quot;project_merge_request_list&quot;,&quot;pipelines&quot;]}"></aside>


<div class="broadcast-wrapper gl-rounded-lg gl-overflow-hidden">

<div class="gl-broadcast-message banner js-broadcast-notification-19 red" data-broadcast-banner data-testid="banner-broadcast-message" role="alert">
<div class="gl-broadcast-message-content">
<div class="gl-broadcast-message-icon">
<svg class="s16" data-testid="bullhorn-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#bullhorn"></use></svg>
</div>
<div class="gl-broadcast-message-text">
<h2 class="gl-sr-only">Admin message</h2>
<p>Due to scraping traffic coming through residential proxies, requests using Chrome 159 on Linux are temporarily blocked. If you are a legitimate user affected by mistake, please switch to a different browser.</p>
</div>
</div>
<button class="gl-button btn btn-icon btn-sm btn-default btn-default-tertiary gl-broadcast-message-dismiss js-dismiss-current-broadcast-notification" aria-label="Close" data-id="19" data-expire-date="2027-02-15T11:40:57Z" data-cookie-key="hide_broadcast_message_19" type="button"><svg class="s16 gl-icon gl-button-icon " data-testid="close-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#close"></use></svg>

</button>
</div>




</div>
<div class="panels-container gl-flex gl-gap-3">
<div class="content-panels gl-flex-1 gl-w-full gl-flex gl-gap-0 gl-relative js-content-panels gl-@container/content-panels">
<div class="paneled-view static-panel js-static-panel js-paneled-view content-wrapper">
<div class="panel-header gl-@container/panel">
<div class="panel-header-inner js-panel-header-inner">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"GNOME","item":"https://gitlab.gnome.org/GNOME"},{"@type":"ListItem","position":2,"name":"gtk","item":"https://gitlab.gnome.org/GNOME/gtk"}]}


</script>
<div data-testid="breadcrumb-links" id="js-vue-page-breadcrumbs-wrapper">
<div data-breadcrumbs-json="[{&quot;text&quot;:&quot;GNOME&quot;,&quot;href&quot;:&quot;/GNOME&quot;,&quot;avatarPath&quot;:&quot;/uploads/-/system/group/avatar/8/gnomelogo.png?v=1777306328&quot;},{&quot;text&quot;:&quot;gtk&quot;,&quot;href&quot;:&quot;/GNOME/gtk&quot;,&quot;avatarPath&quot;:&quot;/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339&quot;}]" id="js-vue-page-breadcrumbs"></div>
<div id="js-injected-page-breadcrumbs"></div>
</div>
<div id="js-page-breadcrumbs-extra"></div>



<div class="panel-header-inner-actions">
<div class="js-show-on-project-root">
<div data-can-read-project="true" data-can-request-access="false" data-can-withdraw-access-request="false" data-dashboard-path="/dashboard/projects" data-is-project-empty="false" data-project-full-path="GNOME/gtk" data-project-id="665" data-request-access-path="/GNOME/gtk/-/project_members/request_access" data-sign-in-path="/users/sign_in?redirect_to_referer=yes" data-star-count="302" data-starred="false" data-starrers-path="/GNOME/gtk/-/starrers" data-withdraw-access-request-path="/GNOME/gtk/-/project_members/leave" id="js-home-panel"></div>
</div>


<div class="panel-header-inner-actions-portal-target js-panel-actions-portal-target"></div>
</div>
</div>
</div>
<div class="panel-content">
<div class="panel-content-inner js-static-panel-inner">
<div class="alert-wrapper alert-wrapper-top-space gl-flex gl-flex-col gl-gap-3 container-fluid container-limited">





























</div>


<div class="container-fluid container-limited project-highlight-puc">
<main class="content gl-@container/panel" id="content-body" itemscope itemtype="http://schema.org/SoftwareSourceCode">
<div id="js-drawer-container"></div>
<div class="flash-container flash-container-page sticky" data-testid="flash-container">
<div id="js-global-alerts"></div>
</div>










<div class="gl-base-layout project-home-layout">
<header class="gl-flex gl-flex-wrap gl-items-center gl-justify-between gl-gap-y-3 gl-mt-2 gl-mb-5">
<div class="gl-flex gl-flex-wrap gl-justify-between gl-gap-x-5 gl-gap-y-3 gl-w-full @md/panel:gl-flex-nowrap">
<h1 class="gl-heading-1 !gl-m-0" data-testid="page-heading">
<span class="gl-flex gl-items-center gl-gap-4 gl-pt-2 -gl-mb-5">
<img srcset="/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339&amp;width=48 1x, /uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339&amp;width=96 2x" class="gl-avatar gl-avatar-s48 gl-font-normal gl-self-start gl-shrink-0" height="48" width="48" loading="lazy" itemprop="image" aria-hidden="true" src="/uploads/-/system/project/avatar/665/gtk-logo.png?v=1797766339&amp;width=48" />

<span class="gl-flex gl-items-center gl-flex-wrap gl-gap-x-3 gl-gap-y-1 gl-break-anywhere">
<span data-testid="project-name-content" itemprop="name">gtk</span>
<button class="has-tooltip gl-border-0 gl-bg-transparent gl-p-0 gl-leading-0 gl-text-inherit visibility-icon gl-inline-flex" data-container="body" data-placement="top" title="Public - The project can be accessed without any authentication." type="button" aria-label="Public - The project can be accessed without any authentication."><svg class="s16 gl-fill-icon-subtle" data-testid="earth-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#earth"></use></svg></button>


</span>
</span>




</h1>
</div>
</header>
<div data-testid="base-layout-content">
<div class="gl-detail-layout-container gl-detail-layout-container-has-sidebar" data-testid="detail-layout-container">
<div class="gl-detail-layout-sidebar" data-testid="detail-layout-sidebar">
<div class="project-home-sidebar js-show-on-project-root">
<aside class="project-page-sidebar" data-testid="project-page-sidebar">
<div class="project-page-sidebar-block home-panel-home-desc gl-py-4 gl-border-b gl-border-b-subtle">
<h2 class="gl-text-base gl-font-bold gl-leading-reset gl-text-heading gl-m-0 gl-mb-1">Project information</h2>
<span class="gl-sr-only" data-testid="project-id-content" itemprop="identifier">Project ID: 665</span>
<div class="home-panel-description gl-break-words">
<div class="home-panel-description-markdown read-more-container" data-read-more-height="320" itemprop="description">
<div class="read-more-content read-more-content--has-scrim">
<p data-sourcepos="1:1-1:71" dir="auto">GTK is a multi-platform toolkit for creating graphical user interfaces.</p>
</div>
<div class="js-read-more-trigger gl-hidden gl-w-full gl-h-8 gl-absolute gl-bottom-0 gl-z-2 gl-bg-default">
<button aria-label="Expand project information" type="button" class="gl-button btn btn-md btn-link "><span class="gl-button-text">
<svg class="s14" data-testid="chevron-down-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#chevron-down"></use></svg>
Read more

</span>

</button></div>
</div>
</div>
<div class="gl-mb-2">
<div class="progress repository-languages-bar js-show-on-project-root"><div class="progress-bar has-tooltip" style="width: 91.3%; background-color:#555555" data-html="true" title="&lt;span class=&quot;repository-language-bar-tooltip-language&quot;&gt;C&lt;/span&gt;&amp;nbsp;&lt;span class=&quot;repository-language-bar-tooltip-share&quot;&gt;91.3%&lt;/span&gt;"></div><div class="progress-bar has-tooltip" style="width: 6.55%; background-color:#663399" data-html="true" title="&lt;span class=&quot;repository-language-bar-tooltip-language&quot;&gt;CSS&lt;/span&gt;&amp;nbsp;&lt;span class=&quot;repository-language-bar-tooltip-share&quot;&gt;6.6%&lt;/span&gt;"></div><div class="progress-bar has-tooltip" style="width: 0.57%; background-color:#007800" data-html="true" title="&lt;span class=&quot;repository-language-bar-tooltip-language&quot;&gt;Meson&lt;/span&gt;&amp;nbsp;&lt;span class=&quot;repository-language-bar-tooltip-share&quot;&gt;0.6%&lt;/span&gt;"></div><div class="progress-bar has-tooltip" style="width: 0.31%; background-color:#c6538c" data-html="true" title="&lt;span class=&quot;repository-language-bar-tooltip-language&quot;&gt;SCSS&lt;/span&gt;&amp;nbsp;&lt;span class=&quot;repository-language-bar-tooltip-share&quot;&gt;0.3%&lt;/span&gt;"></div><div class="progress-bar has-tooltip" style="width: 0.28%; background-color:#f34b7d" data-html="true" title="&lt;span class=&quot;repository-language-bar-tooltip-language&quot;&gt;C++&lt;/span&gt;&amp;nbsp;&lt;span class=&quot;repository-language-bar-tooltip-share&quot;&gt;0.3%&lt;/span&gt;"></div></div>
</div>
</div>
<div class="project-page-sidebar-block gl-py-4 gl-border-b gl-border-b-subtle">
<nav class="project-stats">
<ul class="nav gl-gap-y-2 gl-gap-x-5">
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2" href="/GNOME/gtk/-/commits/main"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="commit-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#commit"></use></svg><strong class="project-stat-value">91,440</strong> Commits</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2" href="/GNOME/gtk/-/branches"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="branch-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#branch"></use></svg><strong class="project-stat-value">1,495</strong> Branches</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2" href="/GNOME/gtk/-/tags"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="label-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#label"></use></svg><strong class="project-stat-value">869</strong> Tags</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2" href="/GNOME/gtk/-/releases"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="rocket-launch-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#rocket-launch"></use></svg><strong class="project-stat-value">53</strong> Releases</a>
</li>
</ul>

</nav>
</div>
<div class="project-page-sidebar-block gl-py-4 gl-border-b gl-border-b-subtle">
<div class="project-buttons gl-mb-2 js-show-on-project-root" data-testid="project-buttons">
<ul class="nav gl-gap-y-2 gl-gap-x-5">
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2 btn-default" data-event-tracking="click_readme_on_project_overview" data-event-label="view" href="/GNOME/gtk/-/blob/main/README.md"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="doc-text-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#doc-text"></use></svg>README</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2 btn-default" itemprop="license" data-event-tracking="click_license_on_project_overview" data-event-label="view" href="/GNOME/gtk/-/blob/main/COPYING"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="scale-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#scale"></use></svg><span class="project-stat-value">GNU Library General Public License v2 only</span></a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2 btn-default" data-event-tracking="click_changelog_on_project_overview" data-event-label="view" href="/GNOME/gtk/-/blob/main/NEWS"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="doc-text-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#doc-text"></use></svg>CHANGELOG</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2 btn-default" data-event-tracking="click_contributing_on_project_overview" data-event-label="view" href="/GNOME/gtk/-/blob/main/CONTRIBUTING.md"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="doc-text-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#doc-text"></use></svg>CONTRIBUTING</a>
</li>
<li class="nav-item gl-leading-1">
<a class="nav-link stat-link !gl-px-0 !gl-pb-2 btn-default" data-event-tracking="click_pages_on_project_overview" href="https://gnome.pages.gitlab.gnome.org/gtk"><svg class="s16 gl-fill-icon-subtle gl-mr-3" data-testid="external-link-icon"><use href="/assets/icons-c33971e20f30a791de3ca935bad7098d65eac64b537ff98fed28c2589f917fd9.svg#external-link"></use></svg>GitLab Pages</a>
</li>
</ul>

</div>
</div>


<div class="project-page-sidebar-block gl-pt-4">
<p class="gl-font-bold gl-text-strong gl-m-0 gl-mb-1">Created on</p>
<span>February 08, 2018</span>
</div>
</aside>

</div>

</div>
<div class="gl-detail-layout-content" data-testid="detail-layout-content">
<div class="project-show-files">
<div class="gl-flex navigation-root">
<div id="js-file-browser" style=""></div>
<div class="gl-w-full gl-min-w-0">
<div class="tree-holder gl-clearfix gl-flex gl-flex-col gl-gap-5" id="tree-holder">
<div data-breadcrumbs-can-collaborate="false" data-breadcrumbs-can-edit-tree="false" data-breadcrumbs-can-push-code="false" data-breadcrumbs-can-push-to-branch="false" data-breadcrumbs-new-blob-path="/GNOME/gtk/-/new/main" data-breadcrumbs-new-branch-path="/GNOME/gtk/-/branches/new" data-breadcrumbs-new-dir-path="/GNOME/gtk/-/create_dir/main" data-breadcrumbs-new-tag-path="/GNOME/gtk/-/tags/new" data-breadcrumbs-upload-path="/GNOME/gtk/-/create/main" data-custom-code-dropdown-clients="[]" data-download-links="[{&quot;text&quot;:&quot;zip&quot;,&quot;path&quot;:&quot;/GNOME/gtk/-/archive/main/gtk-main.zip?ref_type=heads&quot;},{&quot;text&quot;:&quot;tar.gz&quot;,&quot;path&quot;:&quot;/GNOME/gtk/-/archive/main/gtk-main.tar.gz?ref_type=heads&quot;},{&quot;text&quot;:&quot;tar.bz2&quot;,&quot;path&quot;:&quot;/GNOME/gtk/-/archive/main/gtk-main.tar.bz2?ref_type=heads&quot;},{&quot;text&quot;:&quot;tar&quot;,&quot;path&quot;:&quot;/GNOME/gtk/-/archive/main/gtk-main.tar?ref_type=heads&quot;}]" data-escaped-ref="main" data-http-url="https://gitlab.gnome.org/GNOME/gtk.git" data-project-id="665" data-project-path="GNOME/gtk" data-project-root-path="/GNOME/gtk" data-ref="main" data-ref-type="heads" data-root-ref="main" data-show-no-ssh-key-message="" data-ssh-url="[email withheld by Lighthouse]:GNOME/gtk.git" data-user-settings-ssh-keys-path="/-/user_settings/ssh_keys" data-web-ide-button-options="{&quot;is_fork&quot;:false,&quot;needs_to_fork&quot;:true,&quot;gitpod_enabled&quot;:false,&quot;is_blob&quot;:false,&quot;show_edit_button&quot;:false,&quot;show_web_ide_button&quot;:false,&quot;show_gitpod_button&quot;:false,&quot;show_pipeline_editor_button&quot;:false,&quot;web_ide_url&quot;:&quot;/-/ide/project/GNOME/gtk/edit/main&quot;,&quot;edit_url&quot;:&quot;&quot;,&quot;pipeline_editor_url&quot;:&quot;/GNOME/gtk/-/ci/editor?branch_name=main&quot;,&quot;gitpod_url&quot;:&quot;&quot;,&quot;user_preferences_gitpod_path&quot;:&quot;/-/profile/preferences#user_gitpod_enabled&quot;,&quot;user_profile_enable_gitpod_path&quot;:&quot;/-/user_settings/profile?user%5Bgitpod_enabled%5D=true&quot;}" data-xcode-url="" id="js-repository-blob-header-app"></div>
<div class="gl-bg-subtle gl-border gl-rounded-lg gl-overflow-clip">
<div class="gl-flex gl-items-center gl-justify-center gl-m-auto" data-history-link="/GNOME/gtk/-/commits/main" data-ref-type="heads" id="js-last-commit">
<div aria-hidden="true" class="gl-flex gl-grow gl-items-center gl-gap-3 gl-p-4">
<div class="gl-animate-skeleton-loader gl-h-7 gl-w-7 gl-shrink-0 gl-rounded-full"></div>
<div class="gl-flex gl-grow gl-flex-col gl-gap-2">
<div class="gl-animate-skeleton-loader gl-h-4 gl-w-30 gl-max-w-full gl-rounded-default"></div>
<div class="gl-animate-skeleton-loader gl-h-3 gl-w-20 gl-max-w-full gl-rounded-default"></div>
</div>
</div>
</div>
<div id="js-blob-auxiliary-viewer"></div>
</div>
<div data-can-download-code="true" data-escaped-ref="main" data-full-name="GNOME / gtk" data-has-revs-file="false" data-project-path="GNOME/gtk" data-project-short-path="gtk" data-ref="main" data-ref-type="heads" id="js-tree-list"></div>

</div>
</div>
</div>

</div>

</div>
</div>

</div>
</div>


</main>
</div>


</div>


</div>
</div>
<div class="paneled-view-portal" id="contextual-panel-portal"></div>
</div>
</div>

</div>


<script>
//<![CDATA[
if ('loading' in HTMLImageElement.prototype) {
  document.querySelectorAll('img.lazy').forEach(img => {
    img.loading = 'lazy';
    let imgUrl = img.dataset.src;
    // Only adding width + height for avatars for now
    // Keep this logic in sync with appendWidthToAvatarUrl in
    // app/assets/javascripts/vue_shared/components/user_avatar/utils.js
    if (imgUrl.indexOf('/avatar/') > -1 && !imgUrl.includes('width=')) {
      const targetWidth = img.getAttribute('width') || img.width;
      imgUrl += imgUrl.includes('?') ? `&width=${targetWidth}` : `?width=${targetWidth}`;
    }
    img.src = imgUrl;
    img.removeAttribute('data-src');
    img.classList.remove('lazy');
    img.classList.add('js-lazy-loaded');
    img.dataset.testid = 'js-lazy-loaded-content';
  });
}

//]]>
</script>
<script>
//<![CDATA[
gl = window.gl || {};
gl.experiments = {};


//]]>
</script>

</body>
</html>

