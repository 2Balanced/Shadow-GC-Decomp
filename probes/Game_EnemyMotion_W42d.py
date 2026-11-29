"""Wave 42: EnemyMotion - include order: boost::function declared before the tree."""
INC = '#include "Game/UnkSingletons.h"\n#include "Game/Enemy.h"\n#include "Game/EnemyRender.h"\n'
REPL = {
  "func_first": [(INC, '#include <boost/function.hpp>\n' + INC)],
  "render_first": [(INC, '#include "Game/EnemyRender.h"\n#include "Game/UnkSingletons.h"\n#include "Game/Enemy.h"\n')],
  "enemy_first": [(INC, '#include "Game/Enemy.h"\n#include "Game/EnemyRender.h"\n#include "Game/UnkSingletons.h"\n')],
}
