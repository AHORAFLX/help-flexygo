# Adapting your code to jQuery 3 before updating to 10.1 <span class="fh-version-tag" title="Available since version 10.1">10.1+</span>

!!! danger "Required if you have your own code"
    Check it before updating if your product or project has its own JavaScript, templates or HTML. If it has none, there is nothing to do.

!!! danger "Before updating to 10.1: this breaks from day one and Migrate does NOT fix it"
    **Non-void** HTML tags written as self-closed — `<i class="x"/>`, `<span/>`, `<div class="col"/>`… — **followed by more content** in HTML that jQuery renders (code, templates, modules or help stored in the database) **look wrong as soon as you update to 10.1**: whatever comes after them ends up inside them (text inside icons, buttons that disappear, misplaced rows).

    **Do not wait for 10.2.** Fix it **before** updating: write the tag with its closing tag, `<i class="x"></i>`. The change works the same with jQuery 2, so you can do it now. How to find them: section **2.1** and the scanner in section **3**.

    If an environment that is already updated breaks and there is no time, the **`jQueryLegacy`** setting (section 5) goes back to jQuery 2 as an **emergency** measure: it is insecure and it disappears in 10.2.

From **version 10.1** on, Flexygo Core serves **jQuery 3.8.0** instead of jQuery 2.2.4, with **jQuery Migrate 3.6.0 in logging mode** until version 10.2. jQuery UI 1.14.2, jquery-validation 1.22.1 and Bootstrap 3.4.1 arrived earlier and work with both.

This closes the four known vulnerabilities of jQuery 2.2.4: **CVE-2020-11022** and **CVE-2020-11023** (the latter is in CISA's KEV catalog: it is being exploited), **CVE-2019-11358** and **CVE-2015-9251**.

The core is already adapted. This page is for **the code of a project or product**: its own JavaScript, its templates and the scripts stored in the configuration database.

!!! warning "Old code keeps working until version 10.2"
    Along with jQuery 3, **jQuery Migrate** is loaded. It brings back what jQuery 3 removed (`.size()`, `.bind()`, `xhr.success()`…) and **logs a warning in the browser console** every time it is used. That way old code keeps working while it is adapted.

    In **version 10.2**, **jQuery Migrate** and the **`jQueryLegacy`** setting are removed. From then on, whatever has not been fixed stops working. It has to be fixed before that.

    There is only one thing Migrate does **not** fix: tags written as `<i class="x"/>` followed by more HTML (section 2.1). Those look wrong from day one with jQuery 3.

[:fontawesome-solid-file-zipper: Download jquery3-scan.zip](../../docs_assets/dowloads/jquery3-scan.zip){ .md-button .md-button--primary }

---

## 1. Steps

1. **Scan** the project with `jquery3-scan.py` (section 3) while still on 10.0. It only reads: it changes nothing.
2. **Fix** it with the table in section 2 and the git recipe in section 4. The fixed code works the same on 10.0.
3. **Update a test environment first** to 10.1 and go through your own screens there with the **browser console** open (section 6): each `JQMIGRATE:` warning says what is old and where it is called from. These warnings do not appear on 10.0.
4. **Fix what it reports** and repeat until there are no errors and no `JQMIGRATE` warnings coming from the project's code. Then update production.
5. Only if something breaks in production and there is no time to fix it: turn on the **`jQueryLegacy`** setting (section 5) as an **emergency switch**. It is insecure and it disappears in 10.2.

If you maintain a **product that others use**, this notice reaches them on its own when they update. Use your release notes to tell them what changes in your own code: [how to do it](../../2ProductDevelopment/3ProductManagement.md#dep-notice).

By far the most frequent case is **`<tag/>` followed by more HTML** (2.1). The rest is rare and is in the table.

---

## 2. What changes and how to fix it

| Category | What it is | What to do |
|---|---|---|
| **A** | Breaks with jQuery 3. Migrate keeps it working until 10.2, except `<tag/>` (2.1), which breaks now | Fix it before 10.2; `<tag/>`, as soon as possible |
| **A2** | Works differently with jQuery 3 | Test the screen where it is used |
| **B** | Deprecated: works, and Migrate warns | Change it when that code is touched |
| **C** | Only matters for jQuery 4 (not in this version) | Inventory |
| **D** | jQuery UI 1.12+ | Review |
| **E** | jquery-validation: custom messages are shown as text | Review messages that contain tags |
| **F** | Bootstrap 3.4.1 sanitizer in popovers and tooltips with `html: true` | Review |

| Before | Now | Cat. |
|---|---|---|
| `'<i class="x"/> text'`, `<div class="a"/><div class="b">` | `'<i class="x"></i> text'`, `<div class="a"></div><div class="b">` | A |
| `$(document).on('ready', fn)` | `$(fn)` | A |
| `.size()` | `.length` | A |
| `.andSelf()` | `.addBack()` | A |
| `.load(fn)`, `.unload(fn)`, `.error(fn)` (as events) | `.on('load', fn)`… | A |
| `xhr.success(fn)` / `.error(fn)` / `.complete(fn)` | `.done(fn)` / `.fail(fn)` / `.always(fn)` | A |
| `$(sel).selector`, `.context` | Keep the selector in your own variable | A |
| `$.browser` | Detect the feature, not the browser | A |
| `$('input').removeAttr('checked')` | `$('input').prop('checked', false)` | A |
| `$('flx-check').removeAttr('checked')` (or any element that is not an `<input>`) | Works the same; `.attr('checked', null)` avoids the Migrate warning | A |
| `$(fn)` and `.ready(fn)` | Now always asynchronous: do not rely on them running immediately | A2 |
| `$.Deferred().then(...)` | Asynchronous, like promises | A2 |
| Top-level `let`, `const` or `class` in `Pages.Script` | jQuery 3 keeps these names in the document. Reopening the page or opening another that declares the same name stops the script with `Identifier … has already been declared`. 10.1 runs each script in its own block, so no edits are needed. | A2 |
| `:visible` / `:hidden` | An element with no box (no height or width) counts as hidden | A2 |
| `.removeAttr('disabled')`, `'required'`… | Same result; on an `<input>`, `.prop('disabled', false)` avoids the warning | B |
| `.bind` / `.unbind` / `.delegate` / `.undelegate` | `.on` / `.off` | B |
| `.hover(f, g)` | `.on('mouseenter', f).on('mouseleave', g)` | B |
| `deferred.pipe(...)` | `.then(...)` | B |
| `.click(fn)`, `$.trim`, `$.isNumeric`, `$.isArray`, `:first`, `:eq(n)`… | Still work in jQuery 3. They change with the move to jQuery 4 | C |
| `dialogClass: 'x'` | Works (Flexygo keeps `$.uiBackCompat` on). For the future, add `classes: { 'ui-dialog': 'x' }` | D |
| jQuery UI `.zIndex()` | No longer exists: compute it or remove it | D |

### 2.1 `<tag/>` followed by more HTML

jQuery 2 turned `<i class="x"/>` into `<i class="x"></i>` before rendering. jQuery 3 no longer does it (that is precisely vulnerability CVE-2020-11022/11023), and the browser treats `<i class="x"/>` as an **open** tag: everything after it goes inside it.

```html
<!-- template -->
<div><i class="flx-icon icon-clock"/> {{Date}}</div>
<!-- jQuery 2 rendered -->      <div><i class="flx-icon icon-clock"></i> 12/11/2026</div>
<!-- jQuery 3 renders -->       <div><i class="flx-icon icon-clock"> 12/11/2026</i></div>
```

The text ends up inside the icon and is shown with the icon font; column headers written with `<div class="col-2"/>` end up nested one inside another; a `<flx-check …/>` check box goes inside the previous one.

- It happens **anywhere HTML is written**: object templates (`Objects_Templates`, `Objects_Templates_Groups`), module `HTMLText`, kanban, timeline and planner templates, property `DirectTemplate`, help, and the project's `.ts`/`.js`.
- It does not happen with a lone tag (`$('<div/>')`), with void tags (`<br/>`, `<img …/>`, `<input …/>`), inside an `<svg>`, when only closing tags follow until the end (`<td><i class="x"/></td>`), or when the next thing closes the parent with a different name (`<flx-code><flx-map …/></flx-code>`).
- **It does happen** if the closing tag that follows is of the same type (`<div><div style="clear:both"/></div><div>…`: that `</div>` closes the inner one and what comes after stays inside the parent), with `<i/>`, `<b/>`, `<a/>`, `<small/>`, `<strong/>` and other formatting tags even if the parent closes next (the browser reopens them afterwards), and always with `<iframe/>` or `<textarea/>` (what follows becomes their text). Also inside a template (`{{IsDefault|bool:<i …/>}}`) or in a tag split over several lines.
- **jQuery Migrate does not warn about this on its own**: its only patch for it brings back the insecure behavior. Flexygo adds its own warning, without changing anything: `JQMIGRATE: HTML tags must be properly nested and closed: …`.
- The fix is always the same and changes nothing with jQuery 2: close the tag, `<i class="x"></i>`.

---

## 3. The scanner

`jquery3-scan.py` comes inside `jquery3-scan.zip`: unzip it before running it. The script (Python 3.8 or later, no dependencies) reads the project and leaves a `.txt` report and a `.json` report in the folder you give it. **It does not write to the repository or the database.** It ends with exit code 0 if there is nothing in category A and 1 if there is.

**With a project** (git repository of the product or the customer):

```bash
python jquery3-scan.py repo C:\repos\MyProduct --out C:\temp\jquery3
```

It reads the project's own `.ts`/`.js` (it skips the core copy, third-party libraries and offline code), the `.cshtml`/`.html` views, the C# that returns JavaScript (`JSCode`) and the `staticdata` scripts of the configuration database: it decodes them (including the `$` that scripts write as `NCHAR(36)`) and reviews, column by column, those that hold JavaScript or HTML. Rows with origin 0 belong to the core and are skipped (`--include-origin0` to see them). The `*_origin_0_system_customizations.sql` scripts are read as text.

**Without a project** (installed application; run by someone with access to SQL Server):

```bash
set SQLCMDPASSWORD=...
python jquery3-scan.py db --server MYSERVER --database MyApp_IC --user flxuser --webroot D:\Sites\MyApp\wwwroot --data-database MyApp_Data --out C:\temp\jquery3
```

- It only runs `SELECT`, with `sqlcmd` (it must be in the `PATH`). Without `--user` it uses Windows authentication. The password is read from `SQLCMDPASSWORD`, never from the command line.
- It reviews the same columns in rows whose origin is not 0, the JavaScript files the project registers in `Plugins` and `Interfaces_Types_JS` (if `--webroot` is given), the `custom/` folder and the SQL of views and procedures that writes `$(` into HTML.
- A vendor DLL with JavaScript inside cannot be reviewed or fixed from here: it belongs to whoever builds it.
- `--no-snippets` leaves the code lines out, so the report can be handed to someone else.

**Columns it reviews:** `Processes.Code` and `JSforParams`; `Modules.ScriptText`, `JSAfterLoad`, `HTMLInit` and `HTMLText`; `Pages.Script`; `Skins.Script`; `Interfaces.Script`; `Objects_Templates.Body`, `Header`, `Footer` and `Empty`; `Objects_Templates_Groups.Header` and `Footer`; `OnChangeJsFunction`, `SearchFunction`, `AllowNewFunction` and `DirectTemplate` of `Objects_Properties`, `Objects_Properties_Templates`, `Processes_Params` and `Reports_Params`; `Scheduler.OnClickJS` and `OnClickDayJS`; the functions and templates of `Timelines_Settings`, `PlannerModeCards`, `PlannerModesObjects` and `Kanban_Settings`; `Tours_Actions.EnterCode` and `LeaveCode`; `Notices.JavaFunction`; `Help.HTMLText` and `Help_Cultures.HTMLText`; `Modules_Containers.TemplateHtml` and `Layouts.LayoutTemplate`. Not the `Offline_*` tables: the offline application ships its own jQuery.

Each warning comes with its category, pattern, location (file and line, or table, column and row key) and the line of code. Measured on seven products, only 3 of 265 warnings were not a real change (a `removeAttr('checked')` on an element that is not an `<input>`, which the scanner cannot tell apart).

---

## 4. With the project in git

1. Your own branch from the product's base branch.
2. **One commit per kind of change**: closed tags, `removeAttr`/`prop`, the rest of the table.
3. `staticdata` changes are made **in the product's database** (or in the script, taking care not to break the JSON) and scripted again with the row's origin.
4. Check:
    - the scanner, at **0 category A warnings**;
    - the product builds against the version 10.1 core;
    - the screens of each warning, with the console free of errors and of the product's `JQMIGRATE` warnings;
    - the product's `dotnet test`.

Every category A fix works the same with jQuery 2.2.4: they can be delivered before updating the core.

---

## 5. The `jQueryLegacy` setting (emergency switch)

**Only for an emergency**: if, after updating, something in the project stops working in production and cannot be fixed right away. It is a setting of the configuration database (*System* group) that, set to `true`, serves **jQuery 2.2.4** again everywhere: the application, the sign-in screens (forgotten password, two-factor…) and the report designer. It is changed from the setting's form, without restarting. With it, Migrate is not loaded, because it needs jQuery 3, so there are no console warnings either.

!!! danger "Insecure, and it disappears in 10.2"
    - **It reopens CVE-2020-11023**, which is being exploited. While it is on, designers see a warning every time the application loads.
    - **It is removed in version 10.2**, together with jQuery 2.2.4 and jQuery Migrate. It is not a way to keep the old code: it is a patch for hours or days while the code is fixed.

- After changing it, sign-in picks it up on the next visit to the sign-in screen or to the application.
- Adapted code (section 2) works with both, so you can fix it with the setting on and turn it off as soon as you are done.

---

## 6. The browser console: what each warning says

With the application already on 10.1, open it, press **F12** (or right-click → **Inspect**) and go to the **Console** tab. Go through the project's screens: every time the code uses something old, a yellow warning starting with **`JQMIGRATE:`** appears, once per message, with the trace of the caller. Expand the trace: the first line that is not from `jquery` or `jquery-migrate` is the code to change (a project file, a template or a script in the database).

To see all the warnings together, type `jQuery.migrateWarnings` in the console.

| The warning says… | What is old | How to fix it |
|---|---|---|
| `HTML tags must be properly nested and closed: …` | A tag written `<i class="x"/>` followed by more HTML. **It already looks wrong** (section 2.1) | Close it: `<i class="x"></i>` |
| `jQuery.fn.size() is deprecated and removed; use the .length property` | `.size()` | `.length` |
| `jQuery.fn.andSelf() is deprecated and removed, use jQuery.fn.addBack()` | `.andSelf()` | `.addBack()` |
| `'ready' event is deprecated` | `$(document).on('ready', fn)` | `$(fn)` |
| `jQuery.fn.load() is deprecated` (also `unload()`, `error()`) | `.load(fn)` as an event | `.on('load', fn)` |
| `jQXHR.success is deprecated and removed` (also `error`, `complete`) | `$.ajax(...).success(fn)` | `.done(fn)`, `.fail(fn)`, `.always(fn)` |
| `jQuery.fn.bind() is deprecated` (also `unbind`, `delegate`, `undelegate`) | `.bind` / `.unbind` / `.delegate` / `.undelegate` | `.on` / `.off` |
| `jQuery.fn.hover() is deprecated` | `.hover(f, g)` | `.on('mouseenter', f).on('mouseleave', g)` |
| `deferred.pipe() is deprecated` | `.pipe(...)` | `.then(...)` |
| `jQuery.fn.removeAttr no longer sets boolean properties: checked` (or `disabled`, `required`…) | `.removeAttr('checked')` on an `<input>` | `.prop('checked', false)`. On an element that is not an `<input>` (`flx-check`, `flx-switch`), `.attr('checked', null)` |
| `jQuery.fn.toggleClass( boolean ) is deprecated` | `.toggleClass(true)` or `(false)` with no class | Give the class: `.toggleClass('x', state)` |
| `jQuery( '#' ) is not a valid selector` | `$('#')` (for example with an empty id) | Check the id is not empty before searching |
| `jQuery.fn.offset() requires a valid DOM element` | `.offset()` on nothing or on `window` | Call it only on an element that exists |
| `JSON-to-JSONP auto-promotion is deprecated` | `$.ajax` with `dataType: 'json'` and `callback=?` in the URL | `dataType: 'jsonp'` |

What does **not** appear in the console, on purpose:

- What only matters for jQuery 4: event shortcuts (`.click(fn)`…), `$.trim`, `$.isNumeric`, `$.isArray`, `$.isFunction`, `$.type`, `$.proxy`, `$.now`, `.css()` with numbers, `.attr(x, false)` and the value of boolean attributes, among others. They work the same in jQuery 3; they are muted so they do not hide what matters now. The scanner lists them as category C.
- Warnings from a third-party library (`bind` in colResizable, mCustomScrollbar, touch-punch, are-you-sure…) belong to the library and need no action.
- The code of the account screens (sign-in, forgotten password) and of the report designer: Migrate is not loaded there. The scanner does read it.

The names of all the warnings and their explanation: [jquery-migrate's warnings.md](https://github.com/jquery/jquery-migrate/blob/3.x-stable/warnings.md).
