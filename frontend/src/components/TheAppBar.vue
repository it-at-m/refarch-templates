<template>
  <v-app-bar color="primary">
    <v-row class="align-center">
      <v-col
        class="d-flex align-center justify-start"
        cols="3"
      >
        <v-app-bar-nav-icon
          class="mx-2"
          data-test="navigation-menu"
          @click="emit('clickedNavIcon')"
        />
        <router-link
          class="text-decoration-none on-primary"
          to="/"
        >
          <v-toolbar-title class="font-weight-bold">
            <span>{{ t("app.name.part1") }}</span>
            <span class="text-secondary">{{ t("app.name.part2") }}</span>
          </v-toolbar-title>
        </router-link>
      </v-col>
      <v-col
        class="d-flex align-center justify-center"
        cols="6"
      >
        <v-text-field
          v-model="query"
          clearable
          data-test="search-field"
          flat
          hide-details
          :label="t('common.actions.search')"
          :prepend-inner-icon="mdiMagnify"
          :rules="[rules.maxLength(20)]"
          theme="dark"
          variant="solo-inverted"
          @keyup.enter="search"
        />
      </v-col>
      <v-col
        class="d-flex align-center justify-end"
        cols="3"
      >
        <theme-toggle-btn class="mr-2" />
        <app-switcher
          v-if="APPSWITCHER_URL"
          :base-url="APPSWITCHER_URL"
          class="mr-2"
          :tags="['global']"
          variant="text"
        />
        <ad2-image-avatar
          v-if="userInfoStore.userInfo !== null"
          :username="userInfoStore.userInfo.preferred_username"
        />
      </v-col>
    </v-row>
  </v-app-bar>
</template>

<script setup lang="ts">
import { mdiMagnify } from "@mdi/js";
import { AppSwitcher } from "@muenchen/appswitcher-vue";
import { ref } from "vue";
import { useI18n } from "vue-i18n";
import { useRules } from "vuetify";

import Ad2ImageAvatar from "@/components/common/Ad2ImageAvatar.vue";
import ThemeToggleBtn from "@/components/common/ThemeToggleBtn.vue";
import { APPSWITCHER_URL } from "@/constants";
import { useSnackbarStore } from "@/stores/snackbar";
import { useUserInfoStore } from "@/stores/userinfo";

const userInfoStore = useUserInfoStore();
const snackbarStore = useSnackbarStore();
const { t } = useI18n();

const query = ref<string>("");

function search() {
  if (query.value !== "" && query.value !== null) {
    snackbarStore.push({
      text: "Sie haben nach " + query.value + " gesucht. ;)",
    });
  }
}

const rules = useRules();

const emit = defineEmits<{
  clickedNavIcon: [];
}>();
</script>
