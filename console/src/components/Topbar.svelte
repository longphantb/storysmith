<script lang="ts">
  import { app } from '../lib/data/store.svelte';
  import { href } from '../lib/router';
  import logo from '../assets/logo.svg';
  import Appearance from './Appearance.svelte';
  import Icon from './Icon.svelte';
  import LiveRun from './LiveRun.svelte';
  import { NAV } from './nav';

  const here = $derived(app.route.name === 'features' && app.route.param ? 'features' : app.route.name);
  const page = $derived(NAV.find((n) => n.route === here)?.label ?? '');
  const place = $derived.by(() => {
    const m = app.model;
    const p = m.projects.find((x) => x.scope === app.scope);
    const top = p ? p.name : m.projects.length > 1 ? 'All projects' : (m.projects[0]?.name ?? '');
    return app.group ? `${top} / ${app.group}` : top;
  });

  function toggleSide() {
    if (matchMedia('(max-width: 900px)').matches) app.menuOpen = !app.menuOpen;
    else app.setPref('folded', !app.prefs.folded);
  }
</script>

<header class="topbar">
  <button class="btn icon plain" type="button" aria-label="Show or hide the project menu" aria-controls="side" onclick={toggleSide}><Icon name="sidebar" /></button>
  <a class="brand" href={href('home')} aria-label="Storysmith home"><img src={logo} alt="" /><span>Story<b>smith</b></span></a>
  <div class="where" aria-label="You are here"><span>{place}</span>{#if page}<span class="sep">/</span><b>{page}</b>{/if}</div>
  <button class="search-btn" type="button" aria-label="Search" onclick={() => (app.paletteOpen = true)}><Icon name="search" /><span>Search</span><span class="kbd">⌘K</span></button>
  <LiveRun />
  <Appearance />
</header>
