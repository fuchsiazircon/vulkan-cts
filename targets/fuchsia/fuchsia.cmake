message("*** Fuchsia")
set(DEQP_TARGET_NAME	"Fuchsia")

<<<<<<< HEAD   (d83ed3 Increase chunk size to 2000 tests)
# Probably these default to off...
=======
# Fuchsia doesn't support OpenGL natively.
>>>>>>> BRANCH (201e6f Fix float_controls2 tests assuming RTE rounding)
set(DEQP_SUPPORT_GLES2	OFF)
set(DEQP_SUPPORT_GLES3	OFF)
set(DEQP_SUPPORT_OPENGL	OFF)
set(DEQP_SUPPORT_EGL	OFF)

set(DEQP_PLATFORM_LIBRARIES "")
