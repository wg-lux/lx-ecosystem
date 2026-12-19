{ pkgs, ... }:

{
  # Everything needed to work on the hub, run the maintenance CLI and build the docs.
  packages = with pkgs; [
    git
    gh
    jq
    actionlint
    zizmor
    osv-scanner
  ];

  languages.python = {
    enable = true;
    package = pkgs.python312;
    uv = {
      enable = true;
      sync.enable = true;
    };
  };

  scripts = {
    lx-eco.exec = ''uv run --no-sync python "$DEVENV_ROOT/scripts/lx_eco.py" "$@"'';
    docs-serve.exec = ''
      uv run --no-sync python "$DEVENV_ROOT/scripts/lx_eco.py" docs
      uv run --no-sync mkdocs serve "$@"
    '';
    components-init.exec = ''git -C "$DEVENV_ROOT" submodule update --init --depth 1 "$@"'';
  };

  # Same entry points locally and in CI.
  tasks = {
    "ci:checks".exec = ''
      set -e
      uv run --no-sync ruff check .
      uv run --no-sync ruff format --check .
      uv run --no-sync pytest
      uv run --no-sync python scripts/lx_eco.py check
      actionlint
      zizmor --min-severity medium .
    '';
    "ci:docs".exec = ''
      set -e
      uv run --no-sync python scripts/lx_eco.py docs
      uv run --no-sync mkdocs build --strict
    '';
  };

  git-hooks.hooks = {
    ruff.enable = true;
    ruff-format.enable = true;
    actionlint.enable = true;
    check-yaml = {
      enable = true;
      excludes = [ "^mkdocs\\.yml$" ]; # uses a !!python/name tag that safe loaders reject
    };
    end-of-file-fixer.enable = true;
    lx-eco-check = {
      enable = true;
      name = "ecosystem.yml, .gitmodules and hub standards";
      entry = "${pkgs.uv}/bin/uv run --quiet --script scripts/lx_eco.py check";
      files = "^(ecosystem\\.yml|\\.gitmodules|BRANCHING\\.md|standards/.*|\\.github/(dependabot\\.yml|ISSUE_TEMPLATE/.*))$";
      pass_filenames = false;
    };
  };

  enterShell = ''
    echo "lx-ecosystem hub. Try: lx-eco status | lx-eco report | docs-serve | components-init"
  '';
}
