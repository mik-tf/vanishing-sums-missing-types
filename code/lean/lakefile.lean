import Lake
open Lake DSL

package missing_types where
  leanOptions := #[⟨`autoImplicit, false⟩]

-- Mathlib pinned at release tag v4.36.0.
require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.36.0"

@[default_target] lean_lib MissingTypes
