"""Patch em crosspoint/src/activities/home/HomeActivity.cpp — quatro pontos
de mudança, mesma estratégia de patches/crosspoint/ e patches/crosspoint-1.5.0/:
OTA apps ficam em índices além de SETTINGS_MENU; indexToMenuItem() devolve
NONE para eles, e o default: do switch passa a tratá-los.

O que mudou na v1.6.5 em relação à v1.5.0:
- o comentário da contagem base agora diz "Library" em vez de "Recents"
  (a âncora 3a é esse texto literal);
- surgiu o tema COVER_GRID, um segundo layout de home com navegação e render
  próprios (CoverGridHomeUi), que monta seus itens por conta própria. Nele a
  entrada do MicroWriter não existe; para não deixar o índice de seleção
  andar até um item que o grid não desenha, 3b só detecta apps OTA quando
  esse tema NÃO está ativo. O tema padrão (LYRA) e os demais listam o item
  normalmente.

O que mudou na 2.1.0: o item opcional do menu pode ser Plugins OU OPDS
(slotItem()). As ancoras antigas ainda casam, mas contar os itens base por
hasOpdsServers erra quando so os Plugins estao ligados: a entrada do app irmao
aparece e apertar nao faz nada. A contagem agora usa slotItem().

O switch dentro da lambda activateSelection e o GUI.drawButtonMenu são iguais
aos da 1.5.0.
"""

path = "crosspoint/src/activities/home/HomeActivity.cpp"
src = open(path).read()

# 3a. getMenuItemCount: incluir otaAppCount na contagem
old_count = "int count = 4;  // File Browser, Library, File transfer, Settings"
new_count = "int count = 4 + otaAppCount;  // File Browser, Library, File transfer, Settings, OTA apps"
assert old_count in src, "getMenuItemCount base count not found"
src = src.replace(old_count, new_count)

# 3b. onEnter: detectar OTA apps logo após hasOpdsServers (exceto no tema COVER_GRID)
old_enter = "hasOpdsServers = OPDS_STORE.hasServers();"
new_enter = (
    "hasOpdsServers = OPDS_STORE.hasServers();\n"
    "  otaAppCount = UITheme::getInstance().hasCoverGridHome() ? 0 : detectOtaApps(otaApps, MAX_OTA_APPS);"
)
assert src.count(old_enter) == 1, "hasOpdsServers assignment not found exactly once"
src = src.replace(old_enter, new_enter)

# 3c. activateSelection: tratamento OTA dentro do default: do switch
old_switch_full = "      default:\n        break;\n    }\n  };"
new_switch_full = (
    "      default: {\n"
    "        // Índices além de SETTINGS_MENU são OTA apps\n"
    "        const int settingsMenuCount = slotItem() != HomeMenuItem::NONE ? 5 : 4;\n"
    "        const int otaIdx = menuIndex - settingsMenuCount;\n"
    "        if (otaIdx >= 0 && otaIdx < otaAppCount) {\n"
    "          switchToOtaApp(otaApps[otaIdx].partitionSubtype);\n"
    "        }\n"
    "        break;\n"
    "      }\n"
    "    }\n"
    "  };"
)
assert src.count(old_switch_full) == 1, "activateSelection switch default: block not found exactly once"
src = src.replace(old_switch_full, new_switch_full)

# 3d. render: adicionar OTA apps no vetor antes de GUI.drawButtonMenu
old_draw = "  GUI.drawButtonMenu("
new_draw = (
    "  for (int i = 0; i < otaAppCount; i++) {\n"
    "    menuItems.push_back(otaApps[i].name);\n"
    "    menuIcons.push_back(Text);\n"
    "  }\n\n  GUI.drawButtonMenu("
)
assert src.count(old_draw) == 1, "GUI.drawButtonMenu( call not found exactly once"
src = src.replace(old_draw, new_draw)

open(path, "w").write(src)
print("HomeActivity.cpp: OK")
