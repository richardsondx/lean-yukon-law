/-!
Core types for the Yukon structure and position-based reference layer.

This module deliberately contains no inferred corpus. Generated per-instrument
shards will instantiate these definitions after source extraction and audit.
-/
namespace LeanYukonLaw

abbrev Subdivision := String

structure Section where
  context : String
  label : String
  subdivisions : List Subdivision
  deriving DecidableEq, Repr

structure Instrument where
  jurisdiction : String
  language : String
  title : String
  sections : List Section
  deriving DecidableEq, Repr

/-- A target is recorded by its exact position in an instrument's section list. -/
structure PositionReference where
  sourcePosition : Nat
  targetPosition : Nat
  targetLabel : String
  deriving DecidableEq, Repr

/-- Check that the recorded position exists and has the stated section label. -/
def referenceAtPosition (sections : List Section) (ref : PositionReference) : Bool :=
  match sections[ref.targetPosition]? with
  | some target => target.label == ref.targetLabel
  | none => false

/-- A true position check certifies that the indexed section has the target label. -/
theorem referenceAtPosition_sound
    (sections : List Section) (ref : PositionReference)
    (h : referenceAtPosition sections ref = true) :
    ∃ target, sections[ref.targetPosition]? = some target ∧ target.label = ref.targetLabel := by
  unfold referenceAtPosition at h
  cases hi : sections[ref.targetPosition]? with
  | none => simp [hi] at h
  | some target =>
    have hlabel : target.label = ref.targetLabel := by
      simpa [hi] using h
    exact ⟨target, rfl, hlabel⟩

/-- Context is part of section identity: body and schedule labels may restart. -/
def sameSectionIdentity (left right : Section) : Bool :=
  left.context == right.context && left.label == right.label

end LeanYukonLaw
