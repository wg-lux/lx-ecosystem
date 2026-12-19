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
    nodejs_24 # Quartz (docs preview and build)
  ];

  # Quartz version used for docs; keep in sync with .github/workflows/{ci,docs}.yml.
  env.QUARTZ_VERSION = "v5.5.0";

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
    # Pinned Quartz checkout outside the repository, built on first use.
    quartz-setup.exec = ''
      set -e
      q="$DEVENV_STATE/quartz-$QUARTZ_VERSION"
      if [ ! -d "$q/node_modules" ]; then
        rm -rf "$q"
        # Progress goes to stderr: stdout returns only the checkout path.
        git -c advice.detachedHead=false clone --quiet --depth 1 --branch "$QUARTZ_VERSION" \
          https://github.com/jackyzha0/quartz.git "$q" >&2
        (cd "$q" && npm ci --no-audit --no-fund --loglevel=error) >&2
      fi
      echo "$q"
    '';
    docs-serve.exec = ''
      set -e
      q=$(quartz-setup)
      uv run --no-sync python "$DEVENV_ROOT/scripts/lx_eco.py" docs
      cd "$q" && npx quartz build --serve -d "$DEVENV_ROOT/docs" -C "$DEVENV_ROOT/quartz.config.yaml" "$@"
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
      q=$(quartz-setup)
      uv run --no-sync python scripts/lx_eco.py docs
      uv run --no-sync python scripts/lx_eco.py check
      (cd "$q" && npx quartz build -d "$DEVENV_ROOT/docs" -C "$DEVENV_ROOT/quartz.config.yaml" -o "$DEVENV_STATE/quartz-site")
    '';
  };

  git-hooks.hooks = {
    ruff.enable = true;
    ruff-format.enable = true;
    actionlint.enable = true;
    check-yaml.enable = true;
    end-of-file-fixer = {
      enable = true;
      excludes = [ "^docs/components/" ]; # generated copies must match their sources
    };
    lx-eco-check = {
      enable = true;
      name = "ecosystem.yml, .gitmodules and hub standards";
      entry = "${pkgs.uv}/bin/uv run --quiet --script scripts/lx_eco.py check";
      files = "^(ecosystem\\.yml|\\.gitmodules|BRANCHING\\.md|standards/.*|docs/.*|\\.github/(dependabot\\.yml|ISSUE_TEMPLATE/.*))$";
      pass_filenames = false;
    };
  };

  enterShell = ''
    echo "lx-ecosystem hub. Try: lx-eco status | lx-eco report | docs-serve | components-init"
  '';
}
