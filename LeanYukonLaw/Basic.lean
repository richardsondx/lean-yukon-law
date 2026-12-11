/-!
Core structural types for Yukon legislation. This starter has no generated corpus.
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

end LeanYukonLaw
