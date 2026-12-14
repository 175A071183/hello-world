---
name: checkmate-hair-cards
description: Workflow for creating game-ready hair cards (hair, beard, fur, tassels, cloth fringe) for Checkmate's 3D chess-piece characters (e.g. the Pawn) using ZBrush, with texture baking and engine export. Use when the user asks to make, fix, review or plan hair/fur cards, hair textures (alpha, depth, root, ID, flow) or hair export for a Checkmate character or piece.
---

# Checkmate – Hair Cards (ZBrush workflow)

Inspired by the reel "Creating Pawn's hair cards using ZBrush" (Mansoor Ahsan,
shared by zbrushtuts). The video itself could not be viewed, so this skill
describes the standard hair-card pipeline, applied to Checkmate's chess-piece
characters. Update it if the original video shows different steps.

## When to use hair cards

- Real-time pieces (game, web viewer): use **hair cards**, not FiberMesh in the
  final asset. FiberMesh is only a source for baking.
- Stylized or very short hair: a sculpted hair mesh may be enough. Ask
  before adding cards.

## Budget per piece (adjust to the target platform)

| Piece           | Hair card tris | Hair texture   |
|-----------------|----------------|----------------|
| Pawn            | 3k – 8k        | 1024² or 2048² |
| Knight (mane)   | 5k – 12k       | 2048²          |
| King / Queen    | 8k – 20k       | 2048²          |

## Steps

### 1. Block the hair shape (ZBrush)
1. Import the piece's base mesh; keep the scale consistent with the project.
2. Sculpt a rough **hair volume** (DynaMesh, about 128 res) to set the silhouette and
   the main clumps. It doubles as the "scalp" layer under the cards.
3. Use Polypaint on the volume to mark the main flow directions.

### 2. Make the strand source (for the texture atlas)
1. On a flat plane, use **FiberMesh** (or the CurveTube / IMM hair brushes) to make
   4–8 strand clumps: thick, medium, thin, flyaways.
2. Vary the length, the clumping and the curl. Keep each clump inside a
   rectangle so it fits a card's UV.
3. Lay the clumps out as an **atlas** (vertical strips) on one plane.

### 3. Bake the hair textures
Bake from the strands onto a flat plane with one UV square. Use ZBrush
(Multi Map Exporter, with the plane as low poly), Marmoset Toolbag, Substance
or Blender:
- **Alpha / opacity** (required)
- **Depth / height**: the root is dark, the tip is light; used for the
  shading gradient
- **Root** gradient
- **ID** (random value per strand): used for colour variation
- **Flow** (tangent) map, if the shader uses anisotropic highlights
- Normal + AO (optional)

Save them as `checkmate/assets/<piece>/hair/T_<Piece>Hair_<Map>.png`
(e.g. `T_PawnHair_Alpha.png`). If that folder layout does not exist yet,
create it and say so.

### 4. Build the cards
1. Make a strip plane: 1 polygon wide, 3–6 segments long (the curve needs
   the segments).
2. UV the strip onto one atlas clump. Duplicate it and change the UVs to other clumps.
3. Place the cards in layers, following the flow painted in step 1:
   - **Base layer:** wide cards that hug the scalp and hide it.
   - **Mid layer:** medium cards that give volume and break up the silhouette.
   - **Top layer:** thin cards and flyaways for detail at the edges.
4. Use ZBrush **ZModeler**, the **Curve Strap Snap** / **IMM Curve** brushes,
   or the Move/Snake Hook brushes to bend the cards. Avoid flat, uniform rows.
5. Paint the scalp under the hair with the hair colour so gaps are not visible.

### 5. Clean up and export
- Point the normals outward or along the head; use two-sided materials, never
  duplicated back faces.
- Sort the cards from the inside out. Some engines draw transparency in vertex
  order.
- Optional vertex colour: R = root→tip gradient, G = random value per card.
- Export the FBX: `checkmate/assets/<piece>/hair/SM_<Piece>Hair.fbx`.
- Use a ZBrush decimation pass only on the scalp mesh, never on the cards.

### 6. Shader and engine notes
- Use **alpha test (cutout)** for the base and mid layers, and alpha blend or
  dithered alpha for the top layer only, to keep sorting problems small.
- Hair shader inputs: the colour comes from Root/Depth (darker roots), ID for
  variation, Flow for anisotropic specular.
- Check the result under the project's lighting and from the chessboard camera
  distance. That is the distance players actually see.

## Review checklist
- [ ] The silhouette reads clearly from the board camera distance
- [ ] No scalp shows through at grazing angles
- [ ] The tri count is within the budget for the piece
- [ ] Textures are named and placed by the convention above
- [ ] No sorting flicker when the camera rotates
- [ ] Hair colour stays consistent across both sides (White / Black)
