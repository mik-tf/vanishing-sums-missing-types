import Lake
open Lake DSL

package missing_types where
  leanOptions := #[⟨`autoImplicit, false⟩]

-- Same Mathlib tag as the keiper-li-sign-runs project.
require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.36.0"

@[default_target] lean_lib MissingTypes
