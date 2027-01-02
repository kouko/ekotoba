# Trial compiles (natural dialect, by hand against the mapping)

1. Term form: Hairstyle "bob cut; length: longer; bangs: blunt
   bangs; tie: loose; marks: ahoge", Hair Colour "base black;
   inner: deep red at nape; streak: white at fringe" compiles to
   "black hair, inner layer dyed deep red at the nape, white
   streaks at the fringe, a longer bob cut, blunt bangs, worn
   loose, ahoge". Cores: name, length_delta, bangs term, loose,
   mark term, base, both patterns with placement terms. Coverage
   full.
2. Tie/mark terms: "hime cut; tie: low twin
   braids; marks: hair intakes, side ahoge — left side longer"
   compiles with tie and both mark terms as cores, prose as
   attribute. Bangs keep relative to hime cut usual straight.
3. Special values: "buzz cut; bangs: none; tie: loose" compiles
   "hair worn off the forehead, worn loose" (positive-only).
4. Legacy: "bob cut; bangs: straight; tie: ponytail — ahoge"
   compiles by legacy fixed sentences, prose marks as attribute,
   nothing promoted to a term.
5. Conflict: compound name with contradicting tie term records
   the rewrite, variant wins, name out of prompt (unchanged rule).
